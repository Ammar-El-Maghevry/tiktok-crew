---
name: tt-script
description: Write a ready-to-film TikTok script with three scored hooks, timed beats, on-screen text and a searchable caption. Use for "TikTok script", "hook", "caption", "اكتب سكربت", "هوك", "كابشن" or "script TikTok".
---

# Script, hooks and caption

Read `tiktok-brand.md` first if it exists.

## 1. Hooks

Pick three formulas from different families in [hooks.json](scripts/hooks.json). Write one hook from each, in the audience's dialect.

Check them with the linter, from this skill's folder:

```bash
python3 scripts/hooklint.py "first hook" "second hook" "third hook"
```

The linter catches mechanical problems. Then score each hook yourself out of 10, with 2 points each for: clear within 2 seconds, specific, creates curiosity, fits the audience, and the video keeps its promise. Rewrite anything under 7. Recommend one and say why.

These scores are editorial judgement. They do not predict views.

## 2. Script

| Time | Voice | Picture | On-screen text |
|---|---|---|---|

- Start on the hook. No greeting or introduction.
- One idea per video, usually 15 to 35 seconds.
- Change the picture or add information every 2 to 4 seconds.
- Keep the hook's promise, then end with one call to action.
- Keep important text away from the bottom and right edge, where the app's buttons sit.

Save the spoken lines to a text file, one beat per line, and check the timing:

```bash
python3 scripts/beats.py script.txt --lang ar
```

## 3. Caption

Open with the phrase the audience would search for. Add short context, one call to action, and 3 to 5 relevant hashtags.

## 4. Before delivery

Run everything through `tt-human`. Remind the user to turn on:

- the AI-generated label for realistic AI images, video or voices
- the commercial content disclosure when promoting a business or sponsor

Business accounts need commercially licensed music.
