<p align="center"><img src="assets/banner.svg" alt="TikTok Crew: your content team inside Claude" width="100%"></p>

<p align="center">
  <a href="https://github.com/Ammar-El-Maghevry/tiktok-crew/actions/workflows/test.yml"><img src="https://github.com/Ammar-El-Maghevry/tiktok-crew/actions/workflows/test.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FFB84D" alt="MIT license"></a>
</p>

<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

**See it in 35 seconds** (sound on):

https://github.com/user-attachments/assets/b2dbe678-5732-412a-a333-39ead2463429

**TikTok Crew gives Claude eight TikTok jobs: strategist, scriptwriter, editor, community manager and more.** It learns how you talk, plans a week you can actually film, writes scripts with three scored hooks, and reviews your results.

It works in Arabic, English and French, dialects included.

## Try it in a minute

In Claude Code:

```text
/plugin marketplace add Ammar-El-Maghevry/tiktok-crew
/plugin install tiktok-crew@tiktok-crew
```

Then say:

> Learn my style, then plan my first week on TikTok with a script and three hooks for each video.

## Meet the crew

| Skill | Job | Ask for |
|---|---|---|
| `tt-brand` | Learns your voice from your own samples | "Learn my style" |
| `tt-viral` | Explains why a video worked, and what to borrow | "Break down this TikTok" |
| `tt-plan` | Plans a week around your real filming time | "Plan my week" |
| `tt-script` | Writes hooks, timed scripts and captions | "Write a script about…" |
| `tt-human` | Removes stock AI phrases | "Make this sound like me" |
| `tt-reply` | Drafts replies to comments and messages | "Answer these comments" |
| `tt-profile` | Scores and rewrites your profile | "Fix my bio" |
| `tt-audit` | Finds what to repeat, stop and test | "Audit my videos" |

## Tools that really run

Four small Python scripts back up the writing. They need Python 3 and nothing else, and they work offline.

```console
$ python3 skills/tt-script/scripts/hooklint.py "Hey guys, in this video I'll show you a perfume"
FIX  Hey guys, in this video I'll show you a perfume
     - opens with a greeting
     - announces the video instead of starting it
```

| Tool | Checks |
|---|---|
| `hooklint.py` | Greetings, slow openings, length and leftover placeholders |
| `beats.py` | Estimated timing, long hooks and long beats |
| `slop.py` | Stock phrases in Arabic, English and French |
| `audit.py` | Each video against your own median |

## Other ways to install

**Copy the skills:**

```bash
git clone https://github.com/Ammar-El-Maghevry/tiktok-crew
mkdir -p ~/.claude/skills
cp -r tiktok-crew/skills/tt-* ~/.claude/skills/
```

**Or ask Claude Code:** "Install the skills from https://github.com/Ammar-El-Maghevry/tiktok-crew"

## What it will not do

- **Post or reply by itself.** You approve and send everything.
- **Promise views.** Hook scores are editorial judgement, not predictions.
- **Invent proof.** Missing prices, results and reviews stay marked as missing.
- **Hide AI media.** It reminds you to use TikTok's AI and commercial labels.

## Contribute

New hook formulas, stock phrases and dialects are welcome. Open an issue or a pull request, and run the tests first:

```bash
python3 -m unittest discover -s tests
```

If the crew saves you an evening of scripting, a star helps other creators find it.

## Credits

The idea of a skill pack for one platform was inspired by [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill). The skills, formulas and code here were written from scratch, with Claude.

The video was made with code by Claude. Its narrator is a synthetic voice from [Kokoro](https://github.com/thewh1teagle/kokoro-onnx), and the chart uses sample data.

[MIT](LICENSE) © Ammar El Maghevry. This is an independent project, not affiliated with TikTok or Anthropic.
