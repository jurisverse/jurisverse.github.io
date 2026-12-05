# Landmark judgments: citation-source batch, 5 December 2026

## Scope
This batch adds **nine** court-referenced annotations to the Landmark Judgments book. The register covers **264** case entries; a case entry is **not** considered fully legally verified merely because its citation appears in an official index or the cited judgment is accessible.

| Judgment | Report citation recorded | Official-source lead | Remaining task |
|---|---|---|---|
| Minerva Mills v Union of India (1980) | (1980) 3 SCC 625; [1981] 1 SCR 206 | [Supreme Court judgment](https://api.sci.gov.in/jonew/judis/4488.pdf) | Check subsequent treatment, particularly Article 31C |
| Kihoto Hollohan v Zachillhu (1992) | 1992 Supp (2) SCC 651; [1992] 1 SCR 686 | [Supreme Court judgment](https://api.sci.gov.in/jonew/judis/12491.pdf) | Check later anti-defection and Speaker-review cases |
| S.R. Bommai v Union of India (1994) | (1994) 3 SCC 1; [1994] 2 SCR 644 | [Supreme Court case listing](https://www.sci.gov.in/aor-examination/) | Obtain and review full judgment and later Article 356 cases |
| L. Chandra Kumar v Union of India (1997) | (1997) 3 SCC 261 | [Supreme Court listing](https://www.sci.gov.in/document/l-chandra-kumar-v-union-of-india-and-ors-1994-supp-6-scr-261/) | Reconcile alternate report metadata; review full judgment |
| Indra Sawhney v Union of India (1992) | 1992 Supp (3) SCC 217; [1992] Supp 2 SCR 454 | [Supreme Court case listing](https://www.sci.gov.in/aor-examination/) | Review later reservations law, including Davinder Singh (2024) |
| I.R. Coelho v State of Tamil Nadu (2007) | (2007) 2 SCC 1; [2007] 1 SCR 706 | [Supreme Court case listing](https://www.sci.gov.in/aor-examination/) | Review complete nine-judge opinions and later application |
| D.K. Basu v State of West Bengal (1997) | (1997) 1 SCC 416; [1996] Supp 10 SCR 284 | [Supreme Court case listing](https://www.sci.gov.in/aor-examination/) | Compare arrest safeguards with current BNSS |
| Githa Hariharan v Reserve Bank of India (1999) | (1999) 2 SCC 228; [1999] 1 SCR 669 | [Supreme Court case listing](https://www.sci.gov.in/aor-examination/) | Check subsequent natural-guardian cases |
| Lalita Kumari v Government of Uttar Pradesh (2013) | (2014) 2 SCC 1; [2013] 14 SCR 713 | [Supreme Court case listing](https://www.sci.gov.in/aor-examination/) | Compare preliminary-inquiry rules under BNSS s.173 |

## Editorial statuses
- `needs_primary_source_review`: case is indexed, but citation and law remain to be investigated.
- `citation_source_recorded`: the case note has a report citation and an official court reference lead; **does not establish full original-judgment review or current precedential status**.
- `verified_on`, `reviewer`, and `original_judgment_url` remain reserved for a documented full legal review, and must not be filled automatically from a citation-index listing.
- `citation_checked_on` records when the citation source was checked, not when the judgment's current validity was established.

The review register script now retains manually entered editorial metadata across regeneration. To check consistency, run `python3 tools/landmarks_register.py --check`. To update source-derived fields while preserving editorial annotations, run `python3 tools/landmarks_register.py --write`.

## Known limitations
This work does **not** certify that all 264 cases remain good law. A full audit requires original judgments, review of later binding benches, current legislation and careful proposition-by-proposition analysis.
