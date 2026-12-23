#!/usr/bin/env python3
"""Estimate the timing of a script written with one spoken beat per line."""
import argparse
import sys

# Rough speaking rates in words per minute. Override with --wpm after timing yourself.
WPM = {"ar": 125, "en": 160, "fr": 165}
HOOK_LIMIT = 3.5
BEAT_LIMIT = 5.0


def timeline(lines, wpm):
    """Return (start, end, text) for every non-empty line."""
    out, clock = [], 0.0
    for line in (raw.strip() for raw in lines):
        if line:
            end = clock + len(line.split()) * 60 / wpm
            out.append((clock, end, line))
            clock = end
    return out


def warnings(beats, target):
    if not beats:
        return ["the script is empty"]
    notes = []
    if beats[0][1] > HOOK_LIMIT:
        notes.append(f"the hook runs {beats[0][1]:.1f}s; shorten it to {HOOK_LIMIT}s or less")
    for number, (start, end, _) in enumerate(beats[1:], 2):
        if end - start > BEAT_LIMIT:
            notes.append(f"beat {number} runs {end - start:.1f}s; split it or change the picture")
    if beats[-1][1] > target:
        notes.append(f"total is {beats[-1][1]:.1f}s, over the {target:g}s target")
    return notes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--lang", choices=WPM, default="en")
    parser.add_argument("--wpm", type=float, help="your own speaking rate")
    parser.add_argument("--target", type=float, default=35, help="maximum seconds")
    args = parser.parse_args(argv)
    if args.wpm is not None and args.wpm <= 0:
        parser.error("--wpm must be above 0")
    with open(args.file, encoding="utf-8-sig") as handle:
        beats = timeline(handle, args.wpm or WPM[args.lang])
    for start, end, text in beats:
        print(f"{start:5.1f}-{end:4.1f}s  {text}")
    notes = warnings(beats, args.target)
    for note in notes:
        print(f"WARN  {note}")
    if not notes:
        print(f"OK    {beats[-1][1]:.1f}s estimated")
    return int(bool(notes))


if __name__ == "__main__":
    sys.exit(main())
