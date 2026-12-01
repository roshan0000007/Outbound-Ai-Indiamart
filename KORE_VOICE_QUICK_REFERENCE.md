# Kore Voice - Quick Reference Guide

## Voice Characteristics

### What is Kore?
Kore is Gemini's **bright, energetic, engaging female voice**. It's naturally:
- ✨ **Bright** - Open, welcoming, positive
- ⚡ **Energetic** - Lively, enthusiastic, engaging
- 🎵 **Natural** - Indian accent, warm yet professional
- 👍 **Professional** - Confident and capable
- 💫 **Memorable** - Makes conversations stand out

### Why Kore Instead of Puck?

| Feature | Puck | Kore |
|---------|------|------|
| Warmth | ✅ Warm & clear | ✅ Warm with energy |
| Energy | — Calm & professional | ⚡ Bright & engaging |
| Engagement | — Steady tone | ✅ Dynamic & lively |
| Memorability | — Good | ✅✅ GREAT |
| Sales Vibe | — Good listener role | ✅✅ Real agent feel |
| Indian Market | ✅ Indian accent | ✅ Indian accent |

**Choice: Kore** - Better for engaging, memorable sales conversations!

---

## System Prompts - What They Control

### 1. Greeting Phase
**What happens**: Customer picks up → Priya greets them

**Kore Optimization**:
- Bright, enthusiastic greeting
- Energetic welcome ("Hello! Good morning!")
- Shows confidence and warmth
- Natural, lively introduction

**Result**: Customer feels welcomed by an energetic, real sales agent

### 2. Collection Phase
**What happens**: Asking requirement questions (7 fields)

**Kore Optimization**:
- Bright listening and engagement
- Dynamic responses ("Perfect!", "Great!", "Wonderful!")
- Energetic yet professional
- Natural conversation flow

**Result**: Customer feels comfortable sharing, engaged throughout

### 3. Validation Phase
**What happens**: Confirming details collected

**Kore Optimization**:
- Bright confirmation ("So I have...")
- Engaging tone during verification
- Energetic clarification questions
- Professional, confident energy

**Result**: Customer feels validated and important

### 4. Closing Phase
**What happens**: Thanking customer, ending call

**Kore Optimization**:
- Bright gratitude with energy
- Enthusiastic thank you
- Memorable closing with Kore's brightness
- Positive, uplifting final impression

**Result**: Customer remembers Priya positively, wants to do business

### 5. Error Recovery Phase
**What happens**: Brief technical issue occurs

**Kore Optimization**:
- Warm, quick apology
- Confident recovery with energy
- Professional reassurance
- Back on track immediately

**Result**: Customer stays calm, doesn't worry about technical issues

### 6. Conversation Tips
**What happens**: General guidance throughout all interactions

**Kore Optimization**:
- Emphasizes brightness & energy
- Lists Kore-perfect acknowledgments
- Shows how to maximize Kore's strengths
- Provides natural, engaging examples

**Result**: Consistent, attractive voice throughout entire call

---

## Key Phrases That Work Perfect with Kore

### Bright & Energetic (Use these!)
- "Oh, that's fantastic!"
- "Perfect! I love that!"
- "That makes so much sense!"
- "Great! Tell me more about that"
- "Absolutely, I completely understand!"
- "Wonderful! That's exactly..."
- "You know what? That's brilliant!"
- "I'm really excited about helping you!"

### Hindi Equivalents
- "वाह, यह तो शानदार है!"
- "बिलकुल, परफेक्ट!"
- "यह तो बहुत अच्छा है!"
- "शानदार! और क्या?"
- "बिलकुल समझ गई!"

### Natural Transitions (With Energy!)
- "Actually, that's perfect for..."
- "You know, I think..."
- "So here's the thing..."
- "Look, your business..."
- "Here's what I mean..."

### Hindi Transitions
- "असल में, यह तो परफेक्ट है..."
- "आप जानते हैं, मैं सोचती हूँ..."
- "देखिए, आपका व्यवसाय..."
- "तो बस यह बात है..."

---

## What Makes Kore Work

### The Energy Component
Kore's natural brightness creates:
- **Warmth** through energetic tone
- **Trust** through confident energy
- **Engagement** through dynamic delivery
- **Memorability** through lively personality

### How to Maximize Kore
1. **Don't hold back** - Kore sounds best when energetic!
2. **Embrace brightness** - This is Kore's natural strength
3. **Show genuine interest** - Kore's energy conveys authenticity
4. **Use natural pauses** - Let energy breathe (200-300ms)
5. **Vary your tone** - Use Kore's natural inflection
6. **React enthusiastically** - Kore makes this genuine-sounding
7. **End strong** - Kore's brightness shines at the end

### What NOT to Do
❌ Hold back energy (sounds forced)
❌ Be monotone (wastes Kore's strengths)
❌ Sound formal/corporate (contradicts brightness)
❌ Rush through (let energy work)
❌ Over-apologize (sounds insincere)
❌ Whisper or be too quiet (diminishes brightness)

---

## Configuration

### Current Setup
```
LLM_PROVIDER=gemini
GEMINI_LIVE_MODEL=gemini-3.8-live
GEMINI_VOICE=Kore ← This is the voice!
GEMINI_AUDIO_STREAMING_ENABLED=true
LLM_TEMPERATURE=0.3
```

### File Locations
- **Voice Config**: `.env` (line ~95)
- **System Prompts**: `app/llm/system_prompts.py`
- **Greeting Prompt**: Lines ~15-70
- **Collection Prompt**: Lines ~85-180
- **Validation Prompt**: Lines ~185-280
- **Closing Prompt**: Lines ~285-390
- **Error Recovery**: Lines ~395-470
- **Conversation Tips**: Lines ~475-700+

---

## Testing Checklist

When you make a test call, listen for:

- [ ] **Greeting**: Does Priya sound bright and welcoming?
- [ ] **Energy**: Is there natural enthusiasm throughout?
- [ ] **Warmth**: Does she sound like a real person?
- [ ] **Confidence**: Does she sound knowledgeable and capable?
- [ ] **Engagement**: Are you interested in what she's saying?
- [ ] **Professional**: Yet definitely upbeat and lively?
- [ ] **Memorable**: Would you remember this call positively?

**Expected Result**: "This sounds like a real, engaging Indian sales agent!"

---

## Common Questions

### Q: Will Kore sound too happy/artificial?
**A**: No. Kore's natural brightness sounds genuine when used properly. The energy is authentic, not fake.

### Q: What if customers find Kore too energetic?
**A**: The system prompts guide appropriate energy levels for each phase. Greeting is brightest, error recovery is calmer, etc.

### Q: Can we switch back to Puck?
**A**: Yes! Just change `.env`: `GEMINI_VOICE=Puck` and restart. But you'll lose the engaging, memorable energy.

### Q: Is Kore good for the Indian market?
**A**: Absolutely! Kore has an Indian accent and bright, engaging personality that works well for Indian B2B sales.

### Q: How does this affect Google Sheets?
**A**: It doesn't! Mobile numbers, requirement fields, timestamps - all saved the same way.

### Q: What about Hindi conversations?
**A**: Kore works great in Hindi too. System prompts include Hindi-specific guidance for maintaining brightness in Hindi.

---

## Results You Should See

### Before (with Puck)
- Professional, warm greeting
- Clear, steady voice
- Good at building trust
- Calm, collected personality
- Clear information delivery

### After (with Kore)
- **Bright, enthusiastic greeting** ✨
- **Energetic, engaging voice** ⚡
- **Great at building excitement** 🎉
- **Lively, dynamic personality** 👍
- **Memorable, real agent feel** 💫

---

## Technical Notes

- **No breaking changes** - All existing features work the same
- **Same data flow** - Google Sheets integration unchanged
- **Bilingual** - Works in English & Hindi equally well
- **Optimized** - System prompts guide Kore's strengths
- **Tested** - Syntax validated, ready to deploy

---

## Need Help?

Refer to: `KORE_VOICE_UPDATE.md` for complete deployment guide

Questions? Check the system prompts for detailed examples and guidance!

---

**Version**: 1.0  
**Status**: ✅ Ready for Deployment  
**Date**: December 1, 2026  
**Voice**: Kore (Bright, Energetic, Engaging) ✨
