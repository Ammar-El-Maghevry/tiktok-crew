#!/usr/bin/env python3
"""Flag mechanical problems in TikTok hooks. It does not predict views."""
import re
import sys

MAX_WORDS = 14
GREETINGS = re.compile(
    r"^(hi|hey|hello|welcome|good morning|السلام عليكم|مرحبا|أهلا|اهلا|bonjour|salut|coucou)\b", re.I)
WARMUPS = re.compile(
    r"(in this video|today i('m| am)|let me tell you|في هذا الفيديو|اليوم سأ|سأتحدث|dans cette vidéo|aujourd'hui je)", re.I)


def lint(hook):
    """Return a list of problems found in one hook."""
    text = re.sub(r"[\u064B-\u0652]", "", hook.strip())
    if not text:
        return ["empty hook"]
    problems = []
    words = len(text.split())
    if words > MAX_WORDS:
        problems.append(f"{words} words; aim for {MAX_WORDS} or fewer")
    if GREETINGS.search(text):
        problems.append("opens with a greeting")
    if WARMUPS.search(text):
        problems.append("announces the video instead of starting it")
    if "[" in text:
        problems.append("still contains a [placeholder]")
    if text.count("!") + text.count("؟") + text.count("?") > 1:
        problems.append("too much punctuation")
    return problems


def main(argv):
    if not argv:
        print('usage: hooklint.py "hook" ["hook" ...]', file=sys.stderr)
        return 2
    failed = False
    for hook in argv:
        problems = lint(hook)
        failed = failed or bool(problems)
        print(f"{'FIX' if problems else 'OK '}  {hook}")
        for problem in problems:
            print(f"     - {problem}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
