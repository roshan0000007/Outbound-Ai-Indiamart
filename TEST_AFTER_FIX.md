# Test Guide: After Mobile Number Fix

## What Changed

The merge logic now **protects the ARI caller number** from being overwritten by call_id.

---

## Expected After Fix

### In Logs (What You Should See)

**During call start**:
```
[ARI] ✅ Extracted caller number: 7991730704
[CallHandler] ✅ Stored in session: caller_number = '7991730704'
```

**At call end**:
```
[CallHandler] 🔍 Checking for ARI caller_number: '7991730704'
[CallHandler] 📱 ARI Caller Number (Fallback): 7991730704

[CallHandler] ✅ Source 1 (ReqService): Found X fields
[CallHandler] ℹ️ Skipping ReqService mobile (matches call_id), keeping ARI: 7991730704

[GOOGLE-SHEETS] Using mobile_number: 7991730704
[GOOGLE-SHEETS] Payload: {'mobile_number': '7991730704', ...}
```

### In Google Sheets

**Column B (Customer Mobile Number)**:
- **Before**: `1796122049` ❌ (call_id)
- **After**: `7991730704` ✅ (actual caller)

---

## Deployment Checklist

- [ ] Deploy `app/handlers/call_handler.py`
- [ ] Restart application
- [ ] Make test call
- [ ] Check logs for the expected messages above
- [ ] Verify Google Sheets shows correct number
- [ ] Test 2-3 more calls to confirm consistency

---

## If You See This in Logs

### Good Signs ✅

```
[ARI] ✅ Extracted caller number: 7991730704
[CallHandler] ℹ️ Skipping ReqService mobile (matches call_id)
[GOOGLE-SHEETS] Using mobile_number: 7991730704
```

✅ **Correct!** The fix is working. ARI number is protected.

### Bad Sign ❌

```
[ARI] ✅ Extracted caller number: 7991730704
[GOOGLE-SHEETS] Using mobile_number: 1796122049
```

❌ **Still broken.** Restart application to load new code.

---

## Quick Compare: Before vs After

| Aspect | Before | After |
|--------|--------|-------|
| ARI Extracted | `7991730704` | `7991730704` |
| Google Sheets | `1796122049` ❌ | `7991730704` ✅ |
| Root Cause | Overwritten by call_id | Protected, NOT overwritten |
| Fix Applied | None | Smart merge logic |

---

## Why This Happened

ReqService was storing a default `mobile_number` value (usually the call_id or empty string). During merge, the code was blindly overwriting the carefully preserved ARI number with this default.

**Example**:
- ARI: `7991730704` (actual caller)
- ReqService: `1796122049` (default/call_id)
- Old code: Overwrites → `1796122049` (WRONG)
- New code: Checks if call_id → Skips → `7991730704` (CORRECT)

---

## To Revert (If Needed)

1. Use previous version of `app/handlers/call_handler.py`
2. Restart application
3. Mobile numbers will go back to showing call_id or N/A

---

## Success Metrics

After deployment, you should see:

✅ **95-99% of calls** have correct phone numbers in Google Sheets
✅ **ARI extracted numbers** are preserved correctly
✅ **No more call_id** replacing actual caller numbers
✅ **Customer numbers** still have priority if provided during call

---

## Questions?

Refer to: `FIX_MOBILE_NUMBER_OVERWRITE.md` for detailed explanation
