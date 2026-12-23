---
name: tt-audit
description: Review TikTok results and decide what to repeat, stop and test. Use for "audit my TikTok", "why did this flop", "analyse my stats", "راجع أرقامي", "لماذا فشل الفيديو" or "analyse mes statistiques".
---

# Weekly audit

Ask for analytics screenshots or a CSV. [sample.csv](sample.csv) shows the columns. Turn screenshots into the same CSV, and leave unreadable cells empty.

Run from this skill's folder:

```bash
python3 scripts/audit.py videos.csv
```

It compares each video with the account's own median.

| Signal | Likely cause | Try |
|---|---|---|
| Low watch time | Weak or misleading hook | New hook, same idea |
| Good watch time, few shares | No reason to send it | Make it useful to a specific friend |
| Good views, few follows | Account topic is unclear | Link the video to a series |

End with three decisions: one thing to **repeat**, one to **stop** and one to **test** next week.

## Rules

- Change one element per test.
- With fewer than five videos, call the findings early signals.
- Name causes as hypotheses. The figures show what happened, not why.
- Never fill in missing figures.
