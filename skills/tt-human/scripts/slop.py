#!/usr/bin/env python3
"""Find stock phrases in Arabic, English and French drafts."""
import json
import re
import sys
from pathlib import Path

PHRASES = json.loads(Path(__file__).with_name("slop.json").read_text(encoding="utf-8"))


def normalize(text):
    """Fold case, curly quotes, Arabic diacritics and alef forms."""
    text = text.lower().replace("\u2019", "'")
    text = re.sub(r"[\u064B-\u0652\u0640]", "", text)
    text = re.sub("[أإآ]", "ا", text)
    return re.sub(r"[^\S\n]+", " ", text).replace("ى", "ي")


def find(text):
    """Return (line number, phrase) for every stock phrase."""
    hits = []
    for number, line in enumerate(normalize(text).split("\n"), 1):
        for lang, phrases in PHRASES.items():
            for phrase in phrases:
                needle = re.escape(normalize(phrase))
                # Arabic prefixes and endings attach to words, so match inside them.
                pattern = needle if lang == "ar" else rf"(?<!\w){needle}"
                if re.search(pattern, line):
                    hits.append((number, phrase))
    return hits


def main(argv):
    if len(argv) != 1:
        print("usage: slop.py FILE   (use - for standard input)", file=sys.stderr)
        return 2
    text = sys.stdin.read() if argv[0] == "-" else Path(argv[0]).read_text(encoding="utf-8-sig")
    hits = find(text)
    for number, phrase in hits:
        print(f"line {number}: {phrase}")
    print(f"{len(hits)} stock phrase(s) found" if hits else "OK  no stock phrases found")
    return int(bool(hits))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
