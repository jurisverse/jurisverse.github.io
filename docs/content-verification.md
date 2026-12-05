# Content verification and editorial workflow

JurisVerse is an AI-generated study aid, not an authoritative legal database. The statements in a published book must not be treated as verified merely because they have a case citation or section number.

## Editing and publishing

1. Edit the source text in `src/content/` rather than only a top-level generated HTML file.
2. Check each changed legal proposition against the **current statutory text** and, for cases, the **original reported judgment**. Record the court, citation, bench and subsequent treatment when available.
3. Prefer primary sources: [India Code](https://www.indiacode.nic.in/), [Supreme Court of India](https://www.sci.gov.in/), [e-Gazette](https://egazette.gov.in/), and official High Court sites. Secondary case databases are convenient discovery tools, not replacements for primary verification.
4. Run `python3 tools/content_audit.py` to flag likely structural problems. Findings require editorial review; this script does **not** verify legal accuracy, holdings, live links, or statutory currency.
5. Rebuild the affected page using `python3 src/build.py src/content/1.1.txt contracts-1.html` (replace the source/output paths as appropriate), or use `./tools/build_all.sh`.
6. Run browser tests using `python3 tools/ftest.py contracts-1` where Playwright and Chrome are installed. Check the page manually on desktop and mobile.
7. Submit a PR, review the generated HTML diff, and merge only after content review. The main branch powers the public site.

## Checklist for every case

- [ ] Correct party names, year, court, report or neutral citation
- [ ] Material facts and actual issue decided
- [ ] Holding and ratio decidendi (not merely an observation)
- [ ] Bench strength and any dissent when material
- [ ] Later overruling, distinguishing, or legislative change checked
- [ ] Statutory provision and section mapping confirmed against primary text
- [ ] Link to original judgment included when available and verified
- [ ] Review date recorded in the PR description

## Known limits

The audit tool catches simple source-format errors, not fabricated authorities or subtle misstatements of law. Findings may include legitimate case names without a year. A clean audit is not certification of accuracy. A lawyer or qualified legal editor should review material used in practice.
