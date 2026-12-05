#!/usr/bin/env python3
"""Basic content-source quality checks. Not a substitute for legal verification.

Usage: python3 tools/content_audit.py
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "content"
REQUIRED = ("@title ", "@paper ", "@sem ", "@intro ")
CASE = re.compile(r"^CASE: (.+?) :: (.+)$")
BAD_LINK = re.compile(r"\]\((https?://[^)]+)\)")

def audit(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    problems = []
    for label in REQUIRED:
        if not any(line.startswith(label) for line in lines):
            problems.append((0, "missing metadata: " + label.strip()))
    ids = set()
    for number, line in enumerate(lines, 1):
        if line.startswith("CASE: "):
            m = CASE.match(line)
            if not m:
                problems.append((number, "malformed CASE (expected name :: description)"))
                continue
            name, description = m.groups()
            if not re.search(r"\b(?:18|19|20)\d{2}\b", name):
                problems.append((number, "case name has no year (review citation)"))
            if len(description.strip()) < 35:
                problems.append((number, "case summary may be too short"))
            ids.add(name)
        if line.startswith("MCQ: "):
            chunks = line[5:].split("||")
            if len(chunks) < 2 or sum(x.strip().startswith("*") for x in chunks[1].split("|")) != 1:
                problems.append((number, "MCQ needs exactly one starred answer"))
        for target in BAD_LINK.findall(line):
            if " " in target:
                problems.append((number, "URL contains whitespace"))
    return problems, len(ids)

def main():
    paths = sorted(p for p in CONTENT.glob("*.txt") if not p.name.endswith(".sel.txt"))
    failures, total_cases = 0, 0
    for path in paths:
        problems, cases = audit(path)
        total_cases += cases
        if problems:
            print(f"{path.relative_to(ROOT)}: {len(problems)} finding(s)")
            for lineno, message in problems[:12]:
                print(f"  line {lineno or '-'}: {message}")
            if len(problems) > 12:
                print(f"  ... {len(problems)-12} more")
            failures += len(problems)
    print(f"Checked {len(paths)} sources; {total_cases} case entries; {failures} potential finding(s).")
    print("Legal holdings, statutory currency and citation authenticity require human verification.")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
