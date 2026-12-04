#!/usr/bin/env python3
"""Zero-dependency CLI picker for the Random Object Dataset (1,240 curated SFW objects).

Interactive web version: https://randomobjectgeneratoronline.com/
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import random
import sys
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "objects.json"


def load_objects() -> list[dict]:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return payload["items"]


def filter_objects(
    items: list[dict],
    category: str | None = None,
    difficulty: str | None = None,
    letter: str | None = None,
) -> list[dict]:
    out = items
    if category and category.lower() != "all":
        cat = category.strip().lower()
        out = [
            o
            for o in out
            if o["category"] == cat
            or o["category_code"] == cat
            or o.get("secondary_category") == cat
        ]
    if difficulty and difficulty.lower() != "all":
        diff = difficulty.strip().lower()
        out = [o for o in out if o["difficulty"] == diff]
    if letter:
        ch = letter.strip().lower()[0]
        out = [o for o in out if o["name"].lower().startswith(ch)]
    return out


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pick random everyday objects from the curated 1,240-item dataset."
    )
    parser.add_argument("-n", "--count", type=int, default=3, help="Number of objects to pick (default: 3)")
    parser.add_argument(
        "-c",
        "--category",
        default="all",
        help="Category slug or code (e.g. everyday, drawing, kitchen, classroom-kids, or all)",
    )
    parser.add_argument(
        "-d",
        "--difficulty",
        choices=["all", "easy", "medium", "hard"],
        default="all",
        help="Filter by drawing/guessing difficulty (default: all)",
    )
    parser.add_argument("-l", "--letter", default=None, help="Filter by starting letter A-Z")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducible picks")
    parser.add_argument(
        "-f",
        "--format",
        choices=["text", "json", "csv"],
        default="text",
        help="Output format (default: text)",
    )
    args = parser.parse_args()

    items = load_objects()
    pool = filter_objects(items, args.category, args.difficulty, args.letter)
    if not pool:
        print("No matching objects found for the given filters.", file=sys.stderr)
        return 1

    rng = random.Random(args.seed)
    k = max(1, min(args.count, len(pool)))
    picks = rng.sample(pool, k)

    if args.format == "json":
        print(json.dumps(picks, ensure_ascii=False, indent=2))
    elif args.format == "csv":
        buf = io.StringIO()
        fields = ["id", "name", "category_name", "difficulty", "visual_cue", "story_hook"]
        writer = csv.DictWriter(buf, fieldnames=fields)
        writer.writeheader()
        for o in picks:
            writer.writerow({key: o[key] for key in fields})
        print(buf.getvalue(), end="")
    else:
        for i, o in enumerate(picks, 1):
            print(f"{i}. {o['name']} — {o['category_name']} ({o['difficulty']}) — {o['visual_cue']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
