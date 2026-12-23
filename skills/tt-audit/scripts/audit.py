#!/usr/bin/env python3
"""Compare each TikTok video with the account's own median."""
import csv
import statistics
import sys

REQUIRED = ("title", "length_s", "avg_watch_s", "views", "shares", "follows")


def number(value):
    """Parse a figure; return None when the cell is empty or unreadable."""
    try:
        return float((value or "").replace(",", "").strip())
    except ValueError:
        return None


def ratio(top, bottom):
    return top / bottom if top is not None and bottom else None


def analyse(rows):
    """Return one result per video, best views first."""
    videos = []
    for row in rows:
        views = number(row["views"])
        videos.append({
            "title": row["title"],
            "views": views,
            "watch": ratio(number(row["avg_watch_s"]), number(row["length_s"])),
            "share": ratio(number(row["shares"]), views),
            "follow": ratio(number(row["follows"]), views),
        })
    medians = {}
    for key in ("views", "watch", "share", "follow"):
        known = [video[key] for video in videos if video[key] is not None]
        medians[key] = statistics.median(known) if known else None

    def low(video, key):
        return video[key] is not None and medians[key] is not None and video[key] < 0.7 * medians[key]

    for video in videos:
        video["vs_median"] = ratio(video["views"], medians["views"])
        video["notes"] = [note for key, note in (
            ("watch", "low watch time: test a new hook"),
            ("share", "few shares: give a reason to send it"),
            ("follow", "few follows: make the account topic clearer"),
        ) if low(video, key)]
    return sorted(videos, key=lambda video: video["views"] or 0, reverse=True)


def show(value, style):
    return "n/a" if value is None else format(value, style)


def main(argv):
    if len(argv) != 1:
        print("usage: audit.py videos.csv", file=sys.stderr)
        return 2
    with open(argv[0], encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [name for name in REQUIRED if name not in (reader.fieldnames or [])]
        if missing:
            print(f"missing columns: {', '.join(missing)}", file=sys.stderr)
            return 2
        results = analyse(list(reader))
    if not results:
        print("no videos in the file", file=sys.stderr)
        return 2
    for video in results:
        print(f"{video['title']}\n  views {show(video['views'], ',.0f')} "
              f"({show(video['vs_median'], '.1f')}x median) | watched {show(video['watch'], '.0%')} | "
              f"shares {show(video['share'], '.2%')} | follows {show(video['follow'], '.2%')}")
        for note in video["notes"]:
            print(f"  - {note}")
    if len(results) < 5:
        print("Fewer than 5 videos: treat these as early signals.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
