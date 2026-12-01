# Bilingual Live Call Transfer Implementation
## Sales Team Queue Transfer in Asterisk ARI

**Implementation Date:** December 2026  
**Status:** ✅ Complete and Ready for Testing  
**Languages Supported:** English (en-IN) and Hindi (hi-IN)

---

## Overview

This document details the complete implementation of bilingual live call transfer to the sales team queue in Asterisk ARI. The system automatically detects when a caller asks about pricing or requests to speak with a human agent, plays a localized transfer message, and seamlessly transfers the call to the sales queue while preserving conversation context.

---

## Architecture & Flow

### 1. Transfer Trigger Detection

**Trigger 1: Pricing/Commercial Inquiry**
- Caller asks: "What is the price?" / "कीमत क्या है?"
- Caller asks: "Can I get a quote?" / "कोटेशन भेजो"
- Caller asks: "What are your rates?" / "रेट कितना है?"
- Caller asks: "Do you offer discounts?" / "Discount मिलेगा?"
- Caller asks: "Bulk pricing?" / "Bulk में कितने का?"

**Trigger 2: Agent/Sales Escalation Request**
- Caller asks: "Can I speak to an agent?" / "Agent से बात करना है"
- Caller asks: "Connect me with sales" / "Sales team से connect करो"
- Caller asks: "I want to talk to a human" / "Kisi human से बात करना है"
- Caller asks: "Transfer to manager" / "Manager को लगवा दो"

### 2. Detection Mechanism

**Component:** `app/llm/gemini_live_provider.py` - Tool Call Handler (Lines 1570-1631)

When Gemini Live detects a transfer trigger, it invokes the `transfer_to_sales_agent()` function:

```python
# In system prompts: Transfer trigger instructions guide Gemini to call this function
transfer_to_sales_agent(reason="pricing_inquiry")  # For pricing questions
transfer_to_sales_agent(reason="agent_request")    # For agent/sales requests
```

**Handler Logic:**
```python
if fc.name == "transfer_to_sales_agent":
    reason = str(args.get("reason", "other")).strip().lower()
    state["transfer_requested"] = True
    state["transfer_reason"] = reason
    # Signal to main orchestration: TRANSFER:{reason}
```

### 3. Transfer Execution Sequence

**Component:** `app/services/call_transfer_service.py` - `CallTransferService.initiate_transfer()`

#### Step 1: Idempotent Guard
```
Prevents duplicate transfer triggers on the same call
Flag: _transfer_in_progress[call_id]
Result: Only first trigger is processed, duplicates are skipped
```

#### Step 2: State Transition
```
Current: ANY_COLLECTION_STATE
↓
Next: TRANSFERRING
Validation: StateTransitionRule validates transition
```

#### Step 3: Play Localized Transfer Message
```
English (en-IN):
"Sure, I will connect you with our sales specialist who can assist you with 
pricing and detailed information. Please hold on while I transfer your call."

Hindi (hi-IN):
"ज़रूर, मैं आपकी कॉल हमारी सेल्स टीम के विशेषज्ञ से कनेक्ट कर रहा हूँ जो आपको 
कीमत और पूरी जानकारी दे पाएंगे। कृपया लाइन पर बने रहें, मैं आपकी कॉल ट्रांसफर कर रहा हूँ।"
```

**Captured in Conversation History:**
```python
await capture_transfer_message(call_id, transfer_msg, reason)
# Recorded as: MessageType.TRANSFER in conversation history
```

#### Step 4: Wait for RTP Playback to Drain
```
Function: _wait_for_rtp_drain(call_id, media_session, timeout_sec=10.0)

Logic:
- Poll media_session.tx_queue.qsize()
- Wait until queue is empty
- Maximum timeout: 10 seconds
- If timeout: log warning but continue anyway (audio may still be transmitting)

Purpose: Ensure transfer message is fully heard before channel transfer
```

#### Step 5: Clean Up Gemini & ExternalMedia
```
Function: _cleanup_gemini_session(call_id, gemini_session)
- Closes Gemini Live WebSocket connection
- Stops audio input stream
- Stops audio output stream

Function: _cleanup_external_media(call_id)
- Removes ExternalMedia channel from bridge
- Deletes ExternalMedia channel
- Cleans up RTP resources
```

#### Step 6: Execute ARI Channel Continuation
```
Function: _execute_ari_transfer(call_id, ari_client)

ARI Request:
POST /ari/channels/{call_id}/continue
{
    "context": "CallCenterQueueIncoming",
    "extension": "CallCenterQueueIncoming",
    "priority": 1
}

Result: Caller channel continues in dialplan at specified context/extension
- Caller is routed to sales team queue
- Call is now handled by sales agent/queue
- Original AI session ends cleanly
```

#### Step 7: Log Transfer Event
```
Logged in call lifecycle with:
- transfer_reason (pricing_inquiry | agent_request | other)
- call_language (en | hi)
- timestamp
- disposition: TRANSFERRED_TO_SALES
```

### 4. State Machine Integration

**New States Added:**
```
TRANSFERRING                 → Transfer request detected
TRANSFER_MESSAGE_PLAYING     → Transfer message being played
TRANSFER_COMPLETE           → Transfer executed, channel routed
```

**Valid Transitions:**
```
VALIDATING_REQUIREMENT      → TRANSFERRING (detected during collection)
ALL_REQUIREMENTS_COMPLETED  → TRANSFERRING (or can wait for closing)
TRANSFERRING               → TRANSFER_MESSAGE_PLAYING
TRANSFER_MESSAGE_PLAYING   → PLAYBACK_DRAINING
PLAYBACK_DRAINING         → TRANSFER_COMPLETE
TRANSFER_COMPLETE         → SESSION_CLEANUP → CALL_TERMINATED
```

---

## Configuration

### Environment Variables (.env)

```ini
# Transfer destination configuration
TRANSFER_CONTEXT=CallCenterQueueIncoming
TRANSFER_EXT=CallCenterQueueIncoming
TRANSFER_PRIORITY=1
```

### Configuration Module (app/core/config.py)

```python
TRANSFER_CONTEXT = os.getenv("TRANSFER_CONTEXT", "CallCenterQueueIncoming")
TRANSFER_EXT = os.getenv("TRANSFER_EXT", "CallCenterQueueIncoming")
TRANSFER_PRIORITY = int(os.getenv("TRANSFER_PRIORITY", "1"))
```

**Defaults:**
- Context: `CallCenterQueueIncoming`
- Extension: `CallCenterQueueIncoming`
- Priority: `1`

These should match your Asterisk dialplan configuration for the sales queue.

---

## Service Initialization

**Location:** `app/main.py` - Lifespan Function

```python
# Initialize call transfer service (bilingual sales team transfer)
try:
    from app.services.call_transfer_service import init_call_transfer_service
    await init_call_transfer_service()
    log.info("[STARTUP] ✓ Call transfer service initialized (bilingual sales queue transfer)")
except Exception as e:
    log.warning(f"[STARTUP] Call transfer service initialization failed: {e}")
```

---

## Files Modified & Created

### New Files
1. **`app/services/call_transfer_service.py`** (410 lines)
   - `CallTransferService` class with bilingual support
   - Transfer trigger detection and execution
   - RTP drain waiting and ARI channel transfer
   - Conversation history integration

### Modified Files
1. **`.env`**
   - Added: `TRANSFER_CONTEXT`, `TRANSFER_EXT`, `TRANSFER_PRIORITY`

2. **`app/core/config.py`**
   - Added configuration variables for transfer destination

3. **`app/llm/system_prompts.py`**
   - Added `_get_transfer_instructions()` function (bilingual)
   - Transfer trigger examples in English and Hindi
   - Guidance for Gemini on when to call `transfer_to_sales_agent()`

4. **`app/llm/gemini_live_provider.py`**
   - Added `transfer_to_sales_agent()` function declaration to tools
   - Added handler for transfer tool calls (lines 1577-1585)
   - Set transfer flag and reason when transfer is requested

5. **`app/services/call_state_machine.py`**
   - Added states: `TRANSFERRING`, `TRANSFER_MESSAGE_PLAYING`, `TRANSFER_COMPLETE`
   - Updated `VALID_TRANSITIONS` to allow transfer from collection/validation phases

6. **`app/services/conversation_capture_service.py`**
   - Added `MessageType.TRANSFER` to enum

7. **`app/services/conversation_integration.py`**
   - Added `capture_transfer_message()` function

8. **`app/main.py`**
   - Added transfer service initialization in startup sequence

---

## Testing Guide

### Test Environment Setup

1. **Verify Configuration**
   ```bash
   # Check .env has transfer settings
   grep TRANSFER_CONTEXT .env
   grep TRANSFER_EXT .env
   grep TRANSFER_PRIORITY .env
   
   # Expected output:
   # TRANSFER_CONTEXT=CallCenterQueueIncoming
   # TRANSFER_EXT=CallCenterQueueIncoming
   # TRANSFER_PRIORITY=1
   ```

2. **Verify Asterisk Dialplan**
   ```
   # Extensions.conf should have:
   [CallCenterQueueIncoming]
   exten => CallCenterQueueIncoming,1,Queue(sales-queue)
   ```

3. **Start Application**
   ```bash
   cd /path/to/anukul-client
   python app/main.py
   # Watch for startup log:
   # [STARTUP] ✓ Call transfer service initialized (bilingual sales queue transfer)
   ```

### Test Scenario 1: English Pricing Inquiry Transfer

**Setup:**
- Incoming call to system
- Language selected: English
- Greeting completed

**Caller Actions:**
```
AI:        "So, what products are you interested in?"
Caller:    "What is your price for cable ties?"
AI:        [Detects pricing inquiry]
           [Calls transfer_to_sales_agent(reason="pricing_inquiry")]
AI:        "Sure, I will connect you with our sales specialist who can 
           assist you with pricing and detailed information. 
           Please hold on while I transfer your call."
[RTP playback drains]
[Asterisk routes call to sales queue]
Sales Agent: [Takes call in sales queue]
```

**Expected Logs:**
```
[Transfer] [call_id] 🔄 STARTING TRANSFER SEQUENCE (reason=pricing_inquiry)
[Transfer] [call_id] ✅ State transitioned to TRANSFERRING
[Transfer] [call_id] 🔊 Playing transfer message (145 chars)
[Transfer] [call_id] ⏳ Waiting for RTP playback to drain before transfer...
[Transfer] [call_id] ✅ RTP playback fully drained
[Transfer] [call_id] 📞 Executing ARI continueInDialplan
[Transfer] [call_id]    ├─ Context: CallCenterQueueIncoming
[Transfer] [call_id]    ├─ Extension: CallCenterQueueIncoming
[Transfer] [call_id]    └─ Priority: 1
[Transfer] [call_id] ✅ ARI continueInDialplan executed successfully
[Transfer] [call_id] ✅ TRANSFER COMPLETE
```

### Test Scenario 2: Hindi Agent Request Transfer

**Setup:**
- Incoming call to system
- Language selected: Hindi
- In middle of collecting company name

**Caller Actions:**
```
AI:        "आपकी कंपनी का नाम क्या है?"
Caller:    "भैया, मुझे agent से बात करनी है। क्या आप मुझे किसी executive से connect कर सकते हो?"
AI:        [Detects agent request in Hindi]
           [Calls transfer_to_sales_agent(reason="agent_request")]
AI:        "ज़रूर, मैं आपकी कॉल हमारी सेल्स टीम के विशेषज्ञ से कनेक्ट कर रहा हूँ 
           जो आपको कीमत और पूरी जानकारी दे पाएंगे। कृपया लाइन पर बने रहें, 
           मैं आपकी कॉल ट्रांसफर कर रहा हूँ।"
[RTP playback drains]
[Asterisk routes call to sales queue]
Sales Agent (Hindi Speaker): [Takes call in sales queue]
```

**Expected Logs:**
```
[Transfer] [call_id] 🔄 STARTING TRANSFER SEQUENCE (reason=agent_request)
[Transfer] [call_id] ✅ State transitioned to TRANSFERRING
[Transfer] [call_id] 🔊 Playing transfer message (175 chars)
[ConvIntegration] ✅ Transfer message captured (reason=agent_request)
[Transfer] [call_id] ⏳ Waiting for RTP playback to drain before transfer...
[Transfer] [call_id] ✅ RTP playback fully drained
[Transfer] [call_id] 📞 Executing ARI continueInDialplan
[Transfer] [call_id] ✅ ARI continueInDialplan executed successfully
[Transfer] [call_id] ✅ TRANSFER COMPLETE
```

### Test Scenario 3: Duplicate Transfer Prevention

**Setup:**
- Call in progress
- First transfer triggered and in progress

**Caller Actions:**
```
AI:        [Processing first transfer]
Caller:    "I also need shipping quotes"
AI:        [Detects another pricing inquiry while first transfer is running]
           [Attempts transfer_to_sales_agent(reason="pricing_inquiry") again]
Result:    [Idempotent guard prevents duplicate]
```

**Expected Logs:**
```
[Transfer] [call_id] 🔄 STARTING TRANSFER SEQUENCE (reason=pricing_inquiry)
[Transfer] [call_id] ✅ State transitioned to TRANSFERRING
...
[Transfer] [call_id] ✅ TRANSFER COMPLETE

[Transfer] [call_id] ⚠️ Transfer already in progress - skipping duplicate trigger
```

### Test Scenario 4: Verify Conversation History

**After transfer completes, verify:**

```python
# In database or conversation history file:
{
    "call_id": "PJSIP/2024-00001",
    "language": "en",
    "conversation": [
        {
            "speaker": "AI",
            "type": "greeting",
            "text": "Hello! Good morning and welcome!...",
            "timestamp": "2026-12-01T14:30:00Z"
        },
        {
            "speaker": "CUSTOMER",
            "type": "customer_response",
            "text": "What is your price for cable ties?",
            "timestamp": "2026-12-01T14:30:15Z"
        },
        {
            "speaker": "AI",
            "type": "transfer",
            "text": "Sure, I will connect you with our sales specialist...",
            "transfer_reason": "pricing_inquiry",
            "timestamp": "2026-12-01T14:30:20Z"
        }
    ],
    "disposition": "TRANSFERRED_TO_SALES",
    "transfer_reason": "pricing_inquiry"
}
```

---

## Troubleshooting

### Issue 1: Transfer Not Triggered

**Symptoms:**
- Caller asks about pricing but transfer doesn't happen
- Logs show no transfer attempt

**Diagnosis:**
1. Check Gemini Live system prompt was reloaded
   ```bash
   # Verify system_prompts.py has _get_transfer_instructions
   grep "transfer_to_sales_agent" app/llm/system_prompts.py
   ```

2. Check transfer tool is in function declarations
   ```bash
   grep "transfer_to_sales_agent" app/llm/gemini_live_provider.py
   ```

3. Check transfer service is initialized
   ```bash
   grep "Call transfer service initialized" logs/application.log
   ```

**Solution:**
- Restart application
- Verify system prompts were updated correctly
- Check Gemini Live function declarations have transfer tool

### Issue 2: RTP Drain Timeout

**Symptoms:**
```
[Transfer] [call_id] ⚠️ RTP drain timeout after 10.0s
```

**Diagnosis:**
1. Transfer message may be too long for 10s timeout
2. RTP TX loop may be blocked or slow
3. Media session may have issues

**Solution:**
- Increase `timeout_sec` parameter in `_wait_for_rtp_drain()`
- Check media service logs for RTP issues
- Verify RTP buffer is not blocked

### Issue 3: ARI Transfer Fails

**Symptoms:**
```
[Transfer] [call_id] ❌ ARI transfer failed: ARI request failed: ...
```

**Diagnosis:**
1. Asterisk ARI not responding
2. Transfer context/extension don't exist in dialplan
3. Invalid channel ID

**Solution:**
1. Verify Asterisk is running
   ```bash
   asterisk -rnvvv
   core show channels  # Should show channel
   ```

2. Verify dialplan configuration
   ```bash
   dialplan show CallCenterQueueIncoming
   # Should show: exten => CallCenterQueueIncoming,1,Queue(...)
   ```

3. Check ARI credentials in config
   ```bash
   grep "ARI_" .env
   ```

### Issue 4: Transfer Tool Not Called

**Symptoms:**
- Gemini doesn't call `transfer_to_sales_agent()` even when pricing is mentioned
- Logs show normal collection continues

**Diagnosis:**
1. Transfer instructions not in system prompt
2. Tool definition missing or incorrect
3. Gemini model configured to use old tools

**Solution:**
1. Verify transfer instructions in system prompt
   ```bash
   grep -A 5 "SALES TEAM TRANSFER TRIGGERS" app/llm/system_prompts.py
   ```

2. Verify tool definition in gemini_live_provider.py
   ```bash
   grep -A 10 'name="transfer_to_sales_agent"' app/llm/gemini_live_provider.py
   ```

3. Force reload by restarting application

---

## Performance Considerations

### RTP Drain Timeout
- **Default:** 10 seconds
- **Recommended:** 10-15 seconds for typical transfer messages
- **Maximum:** 20 seconds (beyond this, may indicate system issue)

### Transfer Message Duration
- **English:** ~3-4 seconds for Kore voice
- **Hindi:** ~4-5 seconds for Kore voice
- **Comfortable Buffer:** 5-7 seconds total

### ARI Request Latency
- **Typical:** 100-500ms for `continueInDialplan`
- **If > 2s:** Check Asterisk load/performance

---

## Monitoring & Metrics

### Key Metrics to Track

1. **Transfer Rate**
   ```
   Total Transfers / Total Calls = Transfer Rate %
   Target: Depends on business (typically 5-15%)
   ```

2. **Average Time to Transfer**
   ```
   From transfer_requested to transfer_complete
   Target: < 5 seconds
   ```

3. **Transfer Success Rate**
   ```
   Successful Transfers / Requested Transfers = Success Rate %
   Target: > 95%
   ```

4. **RTP Drain Success**
   ```
   Completed Drains / All Drain Attempts
   Target: 99%+
   ```

### Logging Query Examples

**Find all transfers in logs:**
```bash
grep "TRANSFER SEQUENCE" logs/application.log
```

**Find failed transfers:**
```bash
grep "❌.*transfer" logs/application.log
```

**Find slow transfers (> 5s):**
```bash
# Parse logs and calculate elapsed time
```

---

## Production Deployment Checklist

- [ ] Update `.env` with correct `TRANSFER_CONTEXT`, `TRANSFER_EXT`, `TRANSFER_PRIORITY`
- [ ] Verify Asterisk dialplan has matching context/extension
- [ ] Verify sales queue exists: `queue show sales-queue` in Asterisk CLI
- [ ] Test English transfer scenario with live call
- [ ] Test Hindi transfer scenario with live call
- [ ] Monitor logs for 24 hours
- [ ] Verify conversation history captures transfer events
- [ ] Check ARI request latencies are acceptable
- [ ] Verify RTP drain is completing successfully
- [ ] Set up alerts for transfer failures
- [ ] Document transfer statistics

---

## Summary of Implementation

| Component | File | Status |
|-----------|------|--------|
| Transfer Service | `app/services/call_transfer_service.py` | ✅ Created |
| Gemini Tool Integration | `app/llm/gemini_live_provider.py` | ✅ Updated |
| System Prompts | `app/llm/system_prompts.py` | ✅ Updated |
| State Machine | `app/services/call_state_machine.py` | ✅ Updated |
| Conversation Capture | `app/services/conversation_integration.py` | ✅ Updated |
| Configuration | `app/core/config.py` | ✅ Updated |
| Application Startup | `app/main.py` | ✅ Updated |
| Environment Config | `.env` | ✅ Updated |

**Total Lines of Code Added:** ~600 lines  
**Files Created:** 1 (call_transfer_service.py)  
**Files Modified:** 8  
**Languages Supported:** 2 (English & Hindi)  
**Transfer Triggers:** 2 (Pricing & Agent Request)  

---

## End-to-End Flow Diagram

```
┌─ Incoming Call
│
├─ Greeting → Collection Phase (Gemini Live)
│
├─ Caller Response Analysis
│  ├─ Pricing Question Detected?
│  │  └─ Call: transfer_to_sales_agent(reason="pricing_inquiry")
│  │
│  └─ Agent Request Detected?
│     └─ Call: transfer_to_sales_agent(reason="agent_request")
│
├─ State: TRANSFERRING
│
├─ Play Transfer Message (Localized: English/Hindi)
│
├─ State: TRANSFER_MESSAGE_PLAYING
│
├─ Wait for RTP Playback to Drain
│
├─ Cleanup Gemini Live Session
│
├─ Cleanup ExternalMedia Channel
│
├─ Execute ARI continueInDialplan
│  └─ POST /ari/channels/{call_id}/continue
│     {
│         "context": "CallCenterQueueIncoming",
│         "extension": "CallCenterQueueIncoming",
│         "priority": 1
│     }
│
├─ State: TRANSFER_COMPLETE
│
├─ Caller Routed to Sales Queue
│
└─ Sales Agent Answers
   └─ Conversation history preserved for context
```

---

## Questions & Support

For issues or questions regarding this implementation:

1. Check the **Troubleshooting** section above
2. Review the **Testing Guide** for verification steps
3. Examine logs for specific error messages
4. Verify all configuration parameters are correct
5. Ensure Asterisk dialplan is properly configured

---

**Implementation Complete** ✅  
Ready for integration testing and production deployment.
