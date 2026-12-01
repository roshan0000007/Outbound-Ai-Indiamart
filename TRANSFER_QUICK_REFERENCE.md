# Bilingual Call Transfer - Quick Reference

## File Overview

### Core Implementation
- **`app/services/call_transfer_service.py`** - Main transfer service with all transfer logic
- **`app/llm/gemini_live_provider.py`** - Tool invocation (transfer detection)
- **`app/services/call_state_machine.py`** - State management for transfer states

### Configuration
- **`.env`** - `TRANSFER_CONTEXT`, `TRANSFER_EXT`, `TRANSFER_PRIORITY`
- **`app/core/config.py`** - Config variables loading

### Integration
- **`app/main.py`** - Service initialization
- **`app/llm/system_prompts.py`** - Transfer trigger instructions
- **`app/services/conversation_capture_service.py`** - Message type enum
- **`app/services/conversation_integration.py`** - Capture function

---

## Configuration Quick Start

### 1. Set Environment Variables (.env)
```ini
TRANSFER_CONTEXT=CallCenterQueueIncoming
TRANSFER_EXT=CallCenterQueueIncoming
TRANSFER_PRIORITY=1
```

### 2. Update Asterisk Dialplan
```
[CallCenterQueueIncoming]
exten => CallCenterQueueIncoming,1,Queue(sales-queue)
```

### 3. Verify Service Initialization
Watch logs on startup:
```
[STARTUP] ✓ Call transfer service initialized (bilingual sales queue transfer)
```

---

## Transfer Trigger Examples

### English Examples
| Trigger | Example |
|---------|---------|
| Pricing | "What is the price?" |
| Pricing | "Can you give me a quote?" |
| Pricing | "What are your rates?" |
| Agent | "Can I speak to an agent?" |
| Agent | "Connect me with the sales team" |
| Agent | "I want to talk to a human" |

### Hindi Examples
| Trigger | Example |
|---------|---------|
| Pricing | "कीमत क्या है?" |
| Pricing | "कोटेशन भेजो" |
| Pricing | "रेट कितना है?" |
| Agent | "Agent से बात करना है" |
| Agent | "Sales team से connect करो" |
| Agent | "Manager को लगवा दो" |

---

## Transfer Messages (Bilingual)

### English
```
"Sure, I will connect you with our sales specialist who can assist you 
with pricing and detailed information. Please hold on while I transfer 
your call."
```

### Hindi
```
"ज़रूर, मैं आपकी कॉल हमारी सेल्स टीम के विशेषज्ञ से कनेक्ट कर रहा हूँ 
जो आपको कीमत और पूरी जानकारी दे पाएंगे। कृपया लाइन पर बने रहें, 
मैं आपकी कॉल ट्रांसफर कर रहा हूँ।"
```

---

## State Machine States

### New States for Transfer
```
TRANSFERRING               # Transfer request detected
TRANSFER_MESSAGE_PLAYING   # Playing localized transfer message
TRANSFER_COMPLETE         # Transfer executed, call routed
```

### State Transitions
```
ANY_COLLECTION_STATE → TRANSFERRING → TRANSFER_MESSAGE_PLAYING → TRANSFER_COMPLETE
```

---

## Key Functions

### CallTransferService Methods

| Method | Purpose |
|--------|---------|
| `initiate_transfer()` | Main entry point - orchestrates entire transfer |
| `_wait_for_rtp_drain()` | Waits for audio playback to complete |
| `_cleanup_gemini_session()` | Closes Gemini Live session |
| `_cleanup_external_media()` | Cleans up RTP channel |
| `_execute_ari_transfer()` | Executes ARI continueInDialplan |
| `get_transfer_message()` | Gets bilingual transfer message |

### Integration Functions

| Function | File | Purpose |
|----------|------|---------|
| `capture_transfer_message()` | `conversation_integration.py` | Logs transfer to history |
| `init_call_transfer_service()` | `call_transfer_service.py` | Service initialization |
| `get_call_transfer_service()` | `call_transfer_service.py` | Get service instance |

---

## Logging Examples

### Success Transfer
```
[Transfer] [call_id] 🔄 STARTING TRANSFER SEQUENCE (reason=pricing_inquiry)
[Transfer] [call_id] ✅ State transitioned to TRANSFERRING
[Transfer] [call_id] 🔊 Playing transfer message (145 chars)
[Transfer] [call_id] ⏳ Waiting for RTP playback to drain before transfer...
[Transfer] [call_id] ✅ RTP playback fully drained
[Transfer] [call_id] 📞 Executing ARI continueInDialplan
[Transfer] [call_id] ✅ ARI continueInDialplan executed successfully
[Transfer] [call_id] ✅ TRANSFER COMPLETE
```

### Failed Transfer
```
[Transfer] [call_id] ❌ ARI transfer failed: ARI request failed: ...
```

### Duplicate Prevention
```
[Transfer] [call_id] ⚠️ Transfer already in progress - skipping duplicate trigger
```

---

## ARI Integration

### ARI Request Details
```
Endpoint: POST /ari/channels/{channel_id}/continue
Payload: {
    "context": "CallCenterQueueIncoming",
    "extension": "CallCenterQueueIncoming",
    "priority": 1
}
```

### Expected Response
```
Success: 204 No Content
OR
Success: 200 OK with channel info
```

---

## Testing Commands

### Verify Configuration
```bash
# Check .env
grep TRANSFER_ .env

# Check config loading
python -c "from app.core.config import TRANSFER_CONTEXT, TRANSFER_EXT, TRANSFER_PRIORITY; print(TRANSFER_CONTEXT, TRANSFER_EXT, TRANSFER_PRIORITY)"

# Check system prompts have transfer instructions
grep "transfer_to_sales_agent" app/llm/system_prompts.py

# Check tool is defined
grep -A 5 'name="transfer_to_sales_agent"' app/llm/gemini_live_provider.py

# Check states exist
grep "TRANSFERRING\|TRANSFER_MESSAGE\|TRANSFER_COMPLETE" app/services/call_state_machine.py
```

### Live Testing
```
1. Make call to system
2. Listen to greeting
3. When asked for interest, say pricing question (in English or Hindi)
4. Listen for "Sure, I will connect you with our sales specialist..."
5. Wait for transfer to complete
6. Verify call reaches sales queue
```

---

## Performance Targets

| Metric | Target |
|--------|--------|
| Transfer Detection Time | < 1s |
| Message Playback | 3-5s |
| RTP Drain Time | < 10s |
| ARI Transfer Latency | < 500ms |
| **Total Transfer Time** | **< 20s** |

---

## Monitoring Points

### Key Metrics
- Transfer detection rate
- Transfer success rate (target: > 95%)
- Average transfer time
- RTP drain success rate (target: 99%+)
- ARI request latencies

### Log Monitoring
```bash
# Watch for transfers
tail -f logs/application.log | grep "[Transfer]"

# Count successful transfers
grep "✅ TRANSFER COMPLETE" logs/application.log | wc -l

# Find failed transfers
grep "❌.*transfer" logs/application.log
```

---

## Troubleshooting Quick Links

| Issue | Check |
|-------|-------|
| Transfer not triggered | System prompts, transfer tool definition |
| RTP drain timeout | Media service, RTP buffer |
| ARI transfer fails | Asterisk dialplan, channel ID |
| Wrong message played | Language detection, bilingual message dict |
| State transition error | VALID_TRANSITIONS in call_state_machine.py |
| Transfer message not captured | Conversation capture service initialization |

---

## Customization Guide

### Change Transfer Destination
```python
# In .env
TRANSFER_CONTEXT=your-custom-context
TRANSFER_EXT=your-custom-extension
TRANSFER_PRIORITY=your-priority
```

### Add New Transfer Trigger
```python
# In app/llm/system_prompts.py
# Add to _get_transfer_instructions():
# - Add new phrase to PRICING/AGENT sections
# Update Gemini system prompt guidance

# In app/services/call_transfer_service.py
# Add new reason type for different transfer paths
```

### Change Transfer Message
```python
# In app/services/call_transfer_service.py
# Update language_transfer_messages dict:
self.language_transfer_messages = {
    "en-IN": "Your custom English message",
    "hi-IN": "आपका कस्टम हिंदी संदेश"
}
```

### Adjust RTP Drain Timeout
```python
# In app/services/call_transfer_service.py
# In initiate_transfer() method:
drain_success = await self._wait_for_rtp_drain(
    call_id, 
    media_session, 
    timeout_sec=15.0  # Change from 10.0 to 15.0
)
```

---

## Conversation History Example

```json
{
  "call_id": "PJSIP/2024-00001",
  "language": "en",
  "disposition": "TRANSFERRED_TO_SALES",
  "transfer_reason": "pricing_inquiry",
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
      "text": "What is your price?",
      "timestamp": "2026-12-01T14:30:15Z"
    },
    {
      "speaker": "AI",
      "type": "transfer",
      "text": "Sure, I will connect you with our sales specialist...",
      "transfer_reason": "pricing_inquiry",
      "timestamp": "2026-12-01T14:30:20Z"
    }
  ]
}
```

---

## Common Mistakes to Avoid

❌ **Don't:** Modify transfer message without updating all language versions  
✅ **Do:** Update both English and Hindi versions consistently

❌ **Don't:** Skip RTP drain wait to speed up transfer  
✅ **Do:** Always wait for RTP drain to ensure audio is heard

❌ **Don't:** Hardcode transfer context/extension  
✅ **Do:** Use environment variables for configuration

❌ **Don't:** Remove idempotent guard in transfer service  
✅ **Do:** Keep duplicate prevention to avoid multiple transfers

❌ **Don't:** Ignore failed transfer responses  
✅ **Do:** Log and handle ARI failures gracefully

---

## Support Resources

- Full Implementation: See `CALL_TRANSFER_IMPLEMENTATION.md`
- State Machine Docs: See `app/services/call_state_machine.py`
- Gemini Integration: See `app/llm/gemini_live_provider.py`
- Architecture: See `architecture.md`

---

**Last Updated:** December 2026  
**Status:** ✅ Production Ready
