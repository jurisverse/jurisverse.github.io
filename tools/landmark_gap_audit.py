#!/usr/bin/env python3
"""Report cases present in subject books but not the Landmark Judgments guide.

This reports *candidates*, not a list of judicially established landmark cases.
Different spellings and citation variants require editorial review.

Usage: python3 tools/landmark_gap_audit.py
"""
from collections import defaultdict
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "content"
SUBJECTS = [f"{year}.{term}.txt" for year in range(1, 7) for term in range(1, 6)]
CASE = re.compile(r"^CASE: (.*?) ::", re.M)

def key(name):
    """Approximate, conservative de-duplication only."""
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\s*\((?:18|19|20)\d{2}\)$", "", name).lower())

def main():
    guide = (CONTENT / "landmarks.txt").read_text(encoding="utf-8")
    included = {key(name) for name in CASE.findall(guide)}
    missing = defaultdict(lambda: {"name": "", "subjects": set()})
    all_seen = set()
    for filename in SUBJECTS:
        text = (CONTENT / filename).read_text(encoding="utf-8")
        for name in CASE.findall(text):
            casekey = key(name)
            all_seen.add(casekey)
            if casekey not in included:
                missing[casekey]["name"] = name
                missing[casekey]["subjects"].add(filename[:-4])
    candidates = sorted(missing.values(), key=lambda r: (-len(r["subjects"]), r["name"].casefold()))
    print(f"Guide: {len(included)} unique normalized case names")
    print(f"Subject books: {len(all_seen)} unique normalized case names")
    print(f"Not indexed in guide: {len(candidates)} candidates (not necessarily landmarks)")
    print("Cases appearing in more than one subject book:")
    for row in candidates:
        if len(row["subjects"]) > 1:
            print(f"  {row['name']} [{', '.join(sorted(row['subjects']))}]")
    print("Review all candidates before adding; differences in naming can create false positives.")

if __name__ == "__main__":
    main()
