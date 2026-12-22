#!/usr/bin/env python3
"""LVX Monitor helper (v1, manual edition).

Validates data.json and prints how to update the dashboard.
Standard library only. No API keys, no network calls.

Usage:
    python3 update_data.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data.json"

REQUIRED_PLATFORM_FIELDS = ["name", "handle", "views", "followers", "posts"]


def main() -> int:
    print("LVX Monitor — data.json check")
    print("=" * 40)
    if not DATA.exists():
        print(f"ERROR: {DATA} not found.")
        return 1
    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: data.json is not valid JSON: {exc}")
        return 1

    meta = data.get("_meta", {})
    print(f"Last updated: {meta.get('updated_display') or meta.get('updated') or '(not set)'}")
    print()

    problems = []
    platforms = data.get("platforms", [])
    if not platforms:
        problems.append("No platforms found under 'platforms'.")
    for p in platforms:
        name = p.get("name", "(unnamed)")
        missing = [f for f in REQUIRED_PLATFORM_FIELDS if f not in p]
        if missing:
            problems.append(f"{name}: missing field(s): {', '.join(missing)}")
        print(f"- {name}: views={p.get('views')} followers={p.get('followers')} "
              f"engagement={p.get('engagement')} posts={p.get('posts')}")

    top = data.get("top_posts", [])
    print()
    print(f"Top posts: {len(top)} listed")
    for t in top:
        if not t.get("title") or not t.get("platform"):
            problems.append(f"Top post missing title/platform: {t}")

    print()
    if problems:
        print("PROBLEMS:")
        for prob in problems:
            print(f"  * {prob}")
        return 1

    print("data.json is valid.")
    print()
    print("HOW TO UPDATE THE NUMBERS (v1 is manual):")
    print("  1. Get fresh numbers for each platform.")
    print("  2. Edit data.json: change views / followers / engagement / posts,")
    print("     update the top_posts list, and set _meta.updated and")
    print("     _meta.updated_display to now.")
    print("     Use null for any number a platform does not publish.")
    print("  3. Run this script again to validate.")
    print("  4. Commit and push — GitHub Pages updates within a minute or two.")
    print()
    print("Auto-refresh is not in v1: platform APIs need access tokens,")
    print("and tokens must never be committed to a GitHub repo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
