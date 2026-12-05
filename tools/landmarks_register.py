#!/usr/bin/env python3
"""Inventory landmark cases and check the generated guide. Requires only Python stdlib.

Usage:
    python3 tools/landmarks_register.py --check
    python3 tools/landmarks_register.py --write
This is a structural audit, NOT authentication of citations or legal holdings.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src/content/landmarks.txt"
HTML = ROOT / "landmarks.html"
REGISTER = ROOT / "data/landmarks-review-register.csv"
CASE_RE = re.compile(r"^CASE: (.*?) :: (.*)$")
URL_RE = re.compile(r"\]\((https://[^)]+)\)")
YEAR_RE = re.compile(r"\((18\d{2}|19\d{2}|20\d{2})\)\s*$")
CIT_RE = re.compile(r"\bAIR\s+\d{4}\s+\w+\s+\d+\b|\(\d{4}\)\s+\d+\s+SCC\s+\d+|\[\d{4}\]\s+(?:Supp\s+)?\d*\s*SCR\s+\d+|\b\d{4}\s+INSC\s+\d+\b")
FIELDS = ["unit", "case_name", "year", "report_citations_in_text", "book_links",
          "source_guide_line", "review_status", "original_judgment_url", "verified_on", "reviewer",
          "citation_source_url", "citation_checked_on"]

def collect():
    # Preserve human-entered review metadata when regenerating the derived index.
    previous = {}
    if REGISTER.exists():
        with REGISTER.open(encoding="utf-8", newline="") as f:
            previous = {r["case_name"]: r for r in csv.DictReader(f)}
    unit = ""
    rows = []
    for line_no, line in enumerate(SOURCE.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("# "):
            unit = line[2:].strip()
        match = CASE_RE.match(line)
        if not match:
            continue
        name, body = match.groups()
        citations = sorted(set(CIT_RE.findall(body)))
        urls = URL_RE.findall(body)
        # Existing educational 'Read more' links are NOT proof of original judgments.
        existing = previous.get(name, {})
        rows.append({
            "unit": unit,
            "case_name": name,
            "year": YEAR_RE.search(name).group(1) if YEAR_RE.search(name) else "",
            "report_citations_in_text": "; ".join(citations),
            "book_links": str(sum("jurisverse.github.io/" in url for url in urls)),
            "source_guide_line": str(line_no),
            "review_status": existing.get("review_status") or "needs_primary_source_review",
            "original_judgment_url": existing.get("original_judgment_url", ""),
            "verified_on": existing.get("verified_on", ""),
            "reviewer": existing.get("reviewer", ""),
            "citation_source_url": existing.get("citation_source_url", ""),
            "citation_checked_on": existing.get("citation_checked_on", ""),
        })
    return rows

def check(rows):
    errors = []
    html = HTML.read_text(encoding="utf-8")
    rendered_count = len(re.findall(r'<aside class="box case"', html))
    if rendered_count != len(rows):
        errors.append(f"source has {len(rows)} cases but generated HTML has {rendered_count}")
    if len(set(row["case_name"] for row in rows)) != len(rows):
        errors.append("duplicate case names detected")
    if not rows:
        errors.append("no cases found")
    if not all(row["book_links"] for row in rows):
        errors.append("some case entries lack a subject-book link")
    if REGISTER.exists():
        with REGISTER.open(encoding="utf-8", newline="") as f:
            current = list(csv.DictReader(f))
        if current != rows:
            errors.append("case verification register is stale; rerun --write")
    else:
        errors.append("missing case verification register; run --write")
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true", help="regenerate review register")
    p.add_argument("--check", action="store_true", help="assert source/HTML/register consistency")
    args = p.parse_args()
    rows = collect()
    if args.write:
        REGISTER.parent.mkdir(parents=True, exist_ok=True)
        with REGISTER.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    annotated = sum(bool(row["report_citations_in_text"]) for row in rows)
    referenced = sum(bool(row["citation_source_url"]) for row in rows)
    print(f"{len(rows)} cases; {annotated} with report citations detected; {referenced} with citation source records.")
    if args.check:
        errors = check(rows)
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        if errors:
            return 1
        print("PASS: source, HTML case count, subject links and review register are consistent.")
    print("Recorded citations are not complete legal verification; check judgments and subsequent treatment.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
