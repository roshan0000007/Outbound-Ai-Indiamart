# Debug Guide: Mobile Number Still Showing N/A

## Issue
Mobile number is still showing "N/A" in Google Sheets even after the fix.

## Enhanced Logging Added

I've added comprehensive logging at every step to help diagnose where the caller_number is being lost:

### Step 1: Extract Caller Number from ARI (ari_event_handler.py)
```
[ARI] ✅ Extracted caller number: 9876543210
  OR
[ARI] ⚠️ No caller.number found
[ARI] Channel keys: [list of keys]
[ARI] Caller object: {...}
```

### Step 2: Validate and Pass to Call Handler (ari_event_handler.py)
```
[ARI] ✅ Call started: 1796121585.53384513 from 9876543210 to 1234
[ARI] 📱 Caller Number for Storage: 9876543210
  OR
[ARI] StasisStart: missing dnid (1234) or caller_number (None)
[ARI] Channel payload: {...}
```

### Step 3: Store in Session and ReqService (call_handler.py - on_call_start)
```
[CallHandler] 📱 Received caller_number: '9876543210'
[CallHandler] 📱 Original caller_number: '9876543210'
[CallHandler] 📱 Normalized caller_number: '9876543210'
[CallHandler] ✅ Stored in session: caller_number = '9876543210'
[CallHandler] ✅ Stored in ReqService: mobile_number = '9876543210'
  OR
[CallHandler] ⚠️ Invalid caller_number: None
```

### Step 4: Retrieve at Call End (call_handler.py - on_call_end)
```
[CallHandler] 📋 Session retrieved for 1796121585.53384513
[CallHandler] 📱 caller_number in session: '9876543210'
  OR
[CallHandler] 📱 caller_number in session: 'NOT_FOUND'
```

### Step 5: Merge Requirements (call_handler.py - on_call_end merge logic)
```
[CallHandler] 📱 ARI Caller Number (Fallback): 9876543210
[CallHandler] ✅ Source 1 (ReqService): Found X fields
[CallHandler] 📊 Final merge result: X/8 fields captured
  OR
[CallHandler] ⚠️ ARI Caller Number (Fallback): Not available
```

### Step 6: Google Sheets Save (call_handler.py - Google Sheets section)
```
[GOOGLE-SHEETS] Using mobile_number: 9876543210
[GOOGLE-SHEETS] Payload: {'mobile_number': '9876543210', ...}
  OR
[GOOGLE-SHEETS] Using mobile_number: N/A
```

---

## Troubleshooting Steps

### Check 1: Is caller_number being extracted from ARI?
**What to look for in logs**:
```
[ARI] ✅ Extracted caller number: [NUMBER]
[ARI] 📱 Caller Number for Storage: [NUMBER]
```

**If NOT present**:
- ARI is not providing caller number
- Check: `channel.caller.number` in ARI event
- Possible causes:
  - Caller ID blocked or private
  - Asterisk configuration not sending caller ID
  - Different field path in your ARI setup

### Check 2: Is caller_number stored in session at call start?
**What to look for in logs**:
```
[CallHandler] ✅ Stored in session: caller_number = '9876543210'
[CallHandler] ✅ Stored in ReqService: mobile_number = '9876543210'
```

**If NOT present**:
- Session storage failed
- ReqService failed
- Possible causes:
  - Redis connection issue
  - Session manager error
  - Requirements service error

### Check 3: Is caller_number retrieved from session at call end?
**What to look for in logs**:
```
[CallHandler] 📱 caller_number in session: '9876543210'
```

**If shows 'NOT_FOUND'**:
- Session was lost or cleared
- Different call_id being used
- Possible causes:
  - Session timeout (3600s)
  - Session key mismatch
  - Different call ID in on_call_end

### Check 4: Is caller_number included in merged requirements?
**What to look for in logs**:
```
[CallHandler] 📱 ARI Caller Number (Fallback): 9876543210
```

**If NOT present**:
- ARI number not being used as fallback
- Possible causes:
  - safe_get() returning empty
  - Session retrieval failed
  - Merge logic issue

### Check 5: Is mobile_number saved to Google Sheets?
**What to look for in logs**:
```
[GOOGLE-SHEETS] Using mobile_number: 9876543210
[GOOGLE-SHEETS] Payload: {'mobile_number': '9876543210', ...}
```

**If shows 'N/A'**:
- Requirements doesn't have mobile_number
- Fallback also not working
- One of steps 1-4 failed

---

## Full Log Sequence (Expected)

Here's what a successful call should show:

```
[ARI] ✅ Extracted caller number: 9876543210
[ARI] ✅ Call started: 1796121585.53384513 from 9876543210 to 1234
[ARI] 📱 Caller Number for Storage: 9876543210

[CallHandler] Call start: 1796121585.53384513 from 9876543210
[CallHandler] ✅ Session initialized for 1796121585.53384513
[CallHandler] 📱 Received caller_number: '9876543210'
[CallHandler] 📱 Original caller_number: '9876543210'
[CallHandler] 📱 Normalized caller_number: '9876543210'
[CallHandler] ✅ Stored in session: caller_number = '9876543210'
[CallHandler] ✅ Stored in ReqService: mobile_number = '9876543210'

[CallHandler] 📞 Call ending: 1796121585.53384513
[CallHandler] 📋 Session retrieved for 1796121585.53384513
[CallHandler] 📱 caller_number in session: '9876543210'

[CallHandler] 📱 ARI Caller Number (Fallback): 9876543210
[CallHandler] ✅ Source 1 (ReqService): Found X fields
[CallHandler] 📊 Final merge result: X/8 fields captured

[GOOGLE-SHEETS] Using mobile_number: 9876543210
[GOOGLE-SHEETS] Payload: {'mobile_number': '9876543210', ...}
```

---

## Common Issues & Solutions

### Issue 1: `[ARI] ⚠️ No caller.number found`
**Problem**: ARI is not providing caller number field
**Solutions**:
1. Check ARI channel structure in your Asterisk setup
2. Verify caller ID is being transmitted by phone system
3. Update extract_caller_number() to handle different field paths
4. Example alternate paths:
   - `channel['other']['number']`
   - `channel['exten']`
   - `channel['accountcode']`

### Issue 2: `[ARI] StasisStart: missing ... or caller_number (None)`
**Problem**: Caller number is empty/None
**Solutions**:
1. Check if extract_caller_number() is returning None
2. Verify ARI channel payload (see [ARI] Channel payload log)
3. Confirm phone system is sending caller ID
4. Test with different incoming calls

### Issue 3: `[CallHandler] 📱 caller_number in session: 'NOT_FOUND'`
**Problem**: Session was not updated or was cleared
**Solutions**:
1. Check if on_call_start was actually called
2. Verify session storage succeeded (ReqService log)
3. Check Redis connectivity
4. Verify call_id is consistent between start and end

### Issue 4: `[GOOGLE-SHEETS] Using mobile_number: N/A`
**Problem**: Mobile number not in requirements and not in session
**Solutions**:
1. Check all previous steps - which one failed?
2. Review logs for first missing piece
3. Run test call and analyze full log sequence
4. Check if alternative path is being taken

---

## Testing Guide

### Test 1: Verify ARI Extraction
1. Make incoming call
2. Look for: `[ARI] ✅ Extracted caller number:`
3. If not present, check channel structure

### Test 2: Verify Session Storage
1. Make call and end it
2. Look for: `[CallHandler] ✅ Stored in session:`
3. If not present, check session manager

### Test 3: Verify Session Retrieval
1. Make call and end it
2. Look for: `[CallHandler] 📱 caller_number in session: 'NOT_FOUND'`
3. If NOT_FOUND, session was lost

### Test 4: Verify Merge
1. Make call and end it
2. Look for: `[CallHandler] 📱 ARI Caller Number (Fallback):`
3. Should show actual number if previous steps worked

### Test 5: Verify Google Sheets
1. Make call and end it
2. Look for: `[GOOGLE-SHEETS] Using mobile_number:`
3. Should show number, not 'N/A'
4. Check Google Sheets Column B

---

## Debug Mode

To enable more detailed debugging:

1. **Check all debug logs**:
   Look for:
   ```
   [CallHandler] Session content: {...}
   [ARI] Channel payload: {...}
   ```

2. **Follow specific call_id**:
   Search logs for call_id: `1796121585.53384513`
   Follow from start to end

3. **Check data types**:
   Look for `repr()` output to see exact types:
   ```
   📱 caller_number: '9876543210'  (should be string)
   📱 caller_number: None            (problem!)
   ```

---

## If Still Not Working

1. **Collect Complete Logs**:
   - Copy all logs for one test call
   - Save from call start to call end
   - Include all [ARI], [CallHandler], [GOOGLE-SHEETS] entries

2. **Identify Breaking Point**:
   - Find first missing log message
   - That's where the issue is

3. **Check That Step**:
   - If missing at extraction: ARI channel issue
   - If missing at storage: Session/ReqService issue
   - If missing at retrieval: Session lost issue
   - If missing at merge: Merge logic issue
   - If missing at sheets: Sheet save issue

4. **Fix That Specific Step**:
   - Add more logging if needed
   - Debug that specific component
   - Test fix with new call

---

## Files Modified for Debugging

### app/handlers/ari_event_handler.py
- Enhanced `extract_caller_number()` with debug logging
- Enhanced `handle_stasis_start()` with caller_number logging

### app/handlers/call_handler.py
- Enhanced `on_call_start()` with detailed logging of storage
- Enhanced `on_call_end()` with session retrieval logging
- Enhanced merge logic with fallback logging

---

## Next Action

1. **Deploy these changes**
2. **Make a test call**
3. **Review the logs** using this guide
4. **Identify where it fails**
5. **Report back with the failing step and logs**

This will help us pinpoint exactly where the caller_number is being lost!

---

**Status**: Diagnostic logging added
**Next**: Make test call and check logs
