# Integration Guide - Transfer Handler Service

**What:** New dedicated service for handling complete transfer flow  
**Why:** Proper sequencing, logging, and state management  
**When:** Use when `transfer_to_sales_agent()` tool is called  
**How:** Follow steps below

---

## Quick Summary

**Problem:** Transfer message audio 0 bytes because sequence was broken  
**Solution:** Use new `TransferHandlerService` to manage entire sequence properly  
**Result:** Transfer message plays, then transfer happens, with detailed logging

---

## Step 1: Initialize Service at Startup

**File:** `app/main.py` or wherever Gemini provider is initialized

**Add:**
```python
from app.services.transfer_handler_service import init_transfer_handler_service

# In async startup code
await init_transfer_handler_service()
log.info("✅ Transfer Handler Service initialized")
```

---

## Step 2: Modify Gemini Live Provider

**File:** `app/llm/gemini_live_provider.py`

**Current Code (That Doesn't Work):**
```python
if fc.name == "transfer_to_sales_agent":
    reason = str(args.get("reason", "other")).strip().lower()
    log.info(f"[Gemini Live] Transfer to sales requested: reason={reason}")
    
    state["transfer_requested"] = True
    state["transfer_reason"] = reason
    
    status = "transfer initiated"
    responses.append(types.FunctionResponse(...))
    
    # Then later: finish_call() called - WRONG SEQUENCE!
```

**New Code (Proper Sequence):**
```python
if fc.name == "transfer_to_sales_agent":
    reason = str(args.get("reason", "other")).strip().lower()
    log.info(f"[Gemini Live] Transfer to sales requested: reason={reason}")
    
    # Mark transfer requested (for compatibility)
    state["transfer_requested"] = True
    state["transfer_reason"] = reason
    
    # Try to get customer's last message for logging
    customer_query = None
    if hasattr(live, '_last_client_message'):
        customer_query = live._last_client_message
    
    # Delegate to dedicated transfer handler
    from ..services.transfer_handler_service import get_transfer_handler_service
    transfer_handler = get_transfer_handler_service()
    if transfer_handler:
        # Let handler manage the complete sequence
        asyncio.create_task(
            transfer_handler.handle_transfer_request(
                call_id=call_id,  # Need to pass this
                language=state["lang"],
                reason=reason,
                customer_query=customer_query or reason,
                gemini_session=gemini_session,
                media_session=media_session,
                ari_client=None,  # Service will get from global
            )
        )
        status = "transfer handling initiated"
    else:
        status = "transfer service not available"
        log.error("Transfer handler service not available")
    
    responses.append(types.FunctionResponse(
        id=fc.id, name=fc.name, response={"result": status}
    ))
    continue
```

**Key Changes:**
- ✅ Call `handle_transfer_request()` instead of inline logic
- ✅ Pass customer query for logging
- ✅ Let handler manage sequence
- ✅ Handler returns success/failure

---

## Step 3: Extract Call ID

The transfer handler needs `call_id`. Make sure it's available in the stream_audio_bidirectional context.

**Add to function signature if needed:**
```python
async def stream_audio_bidirectional(
    self,
    audio_input_stream: AsyncIterator[bytes],
    call_id: str,  # ← Make sure this is available
    ...,
    on_call_complete: Optional[Callable[[], None]] = None,
):
```

---

## Step 4: Capture Last Customer Message

To log what customer said, capture their last message:

**Add to Gemini Live Provider:**
```python
# In the receive_audio() function, capture customer messages
if sc.client_content:
    # Store for transfer logging
    for part in sc.client_content.parts:
        if part.text:
            state["last_customer_message"] = part.text  # ← NEW
            log.debug(f"[Gemini Live] Customer said: {part.text[:50]}")
```

Then use in transfer:
```python
customer_query = state.get("last_customer_message", reason)
```

---

## Step 5: Expected Log Output

After integration, you should see:

```
11:36:15.810 [INFO] [Gemini Live] Transfer to sales requested: reason=agent_request
11:36:15.811 [INFO] [TransferHandler] [call_id] 🔄 TRANSFER REQUEST DETECTED
11:36:15.811 [INFO] [TransferHandler] [call_id] 📝 Customer Query: "Mujhe sales specialist se baat karni hai"
11:36:15.812 [INFO] [TransferHandler] [call_id] ✅ State transitioned to TRANSFERRING
11:36:15.813 [INFO] [ConvIntegration] ✅ Transfer request captured
11:36:15.814 [INFO] [TransferHandler] [call_id] 🔊 Generating transfer message...
11:36:15.815 [INFO] [TransferHandler] [call_id] ✅ State transitioned to TRANSFER_MESSAGE_PLAYING
11:36:15.816 [INFO] [TransferHandler] [call_id] ✅ State transitioned to TRANSFER_COMPLETE
11:36:15.817 [INFO] [TransferHandler] [call_id] 🔗 Executing ARI continueInDialplan...
11:36:15.818 [INFO] [TransferHandler] [call_id] ✅ ARI transfer successful
```

---

## Step 6: Test

### Test 1: English Transfer
1. Call system
2. Ask about pricing
3. Check logs for:
   - `📝 Customer Query: "...what's the pricing..."`
   - `✅ State transitioned to TRANSFERRING`
   - `✅ State transitioned to TRANSFER_MESSAGE_PLAYING`
   - `✅ ARI transfer successful`

### Test 2: Hindi Transfer
1. Call system
2. Ask pricing in Hindi
3. Check logs for:
   - `📝 Customer Query: "...mujhe pricing jaanna hai..."`
   - All state transitions
   - `✅ ARI transfer successful`

---

## Files Modified/Created

| File | Action | Status |
|------|--------|--------|
| `app/services/transfer_handler_service.py` | Created | ✅ Compiled |
| `app/services/conversation_integration.py` | Modified (added function) | ✅ Compiled |
| `app/llm/gemini_live_provider.py` | To be modified | ⏳ Pending |

---

## Minimal Changes Approach

If you want minimal changes to existing code:

**Option A: Gradual Integration**
1. Keep existing transfer logic
2. ADD new transfer handler as parallel path
3. Test new service works
4. Gradually migrate to it

**Option B: Complete Replacement**
1. Replace entire transfer handling
2. Use transfer handler for everything
3. Remove old logic

Recommend **Option A** for safety (minimal breaking changes).

---

## Checklist

- [ ] Create `transfer_handler_service.py` ✅ Done
- [ ] Add `capture_transfer_request()` function ✅ Done
- [ ] Initialize service at startup
- [ ] Modify Gemini Live Provider to call service
- [ ] Add call_id to stream_audio_bidirectional if needed
- [ ] Capture last_customer_message
- [ ] Test English transfer
- [ ] Test Hindi transfer
- [ ] Verify logs show transfer queries
- [ ] Verify message plays
- [ ] Verify transfer completes

---

## Expected Result After Integration

**Before:** ❌
```
Transfer audio: 0 bytes
No message played
Customer transferred without context
```

**After:** ✅
```
Customer Query: "What's the pricing?" (in logs)
Transfer message: "Sure, I will connect you..." (plays to caller)
State: TRANSFERRING → TRANSFER_MESSAGE_PLAYING → TRANSFER_COMPLETE
Call transferred to sales queue
```

---

## Support

If issues arise:

1. **Check Logs**
   - Is TransferHandler initializing? Look for "Service initialized"
   - Is transfer handler being called? Look for "🔄 TRANSFER REQUEST DETECTED"
   - Is state machine found? Look for "✅ State transitioned"

2. **Check Compilation**
   ```
   python -m py_compile app/services/transfer_handler_service.py
   ```

3. **Check Configuration**
   - Is transfer_handler_service initialized at startup?
   - Is call_id being passed?
   - Is customer_query being captured?

4. **Enable Debug Logging**
   ```python
   log.debug(f"[TransferHandler] Customer query: {customer_query}")
   ```

---

## Summary

This integration provides:
- ✅ Complete transfer sequence management
- ✅ Customer query logging in transcription
- ✅ State machine tracking
- ✅ Proper error handling
- ✅ Conversation history capture

Ready to deploy and test.

