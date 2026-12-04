"""Print the case boxes of one book: python3 tools/cases_extract.py 1.4"""
import sys,re
p=sys.argv[1]; unit=None
for line in open(f"src/content/{p}.txt"):
    m=re.match(r"^# (\d+) \| (.+)",line)
    if m: unit=m.group(1); print(f"\n## Unit {unit}: {m.group(2).strip()}")
    if line.startswith("CASE: "):
        print(line.strip()[6:])
