---
name: tt-human
description: Remove stock phrases and generic AI-sounding wording from TikTok scripts, captions and replies in Arabic, English or French. Use before delivering any TikTok text, or when the user says "sounds like AI", "make it natural", "اجعله طبيعيا" or "ça sonne IA".
---

# Natural wording

## Steps

1. Save the draft to a file and run the checker from this skill's folder:

   ```bash
   python3 scripts/slop.py draft.txt
   ```

2. Rewrite each flagged phrase. Do not just swap in a synonym: say something concrete, or cut the sentence.
3. Fix what a word list cannot see:
   - lists of three, again and again
   - "it's not just X, it's Y" and its Arabic form "ليس مجرد كذا بل كذا"
   - sentences that all have the same length
   - general claims where a real detail from the user would fit
4. Compare with the samples in `tiktok-brand.md`. Would this person say it aloud?
5. Run the checker again and deliver the clean version, with the main changes in one line.

## Rules

- Never invent an experience, customer or number to sound human.
- Keep dialect, slang and small imperfections that belong to the speaker.
- This improves writing. It does not replace TikTok's AI-generated label where the label is required.
