# Landmark Judgments review log

This increment adds richer annotations to **six** case entries. The guide currently contains **264 case entries**. The other entries were not individually verified in this change. The `Now` field is a study annotation, **not** a claim that the case has been exhaustively checked for all later citing or overruling judgments.

| Case | Reference added | Primary source level | Follow-up |
|---|---|---|---|
| Kesavananda Bharati (1973) | (1973) 4 SCC 225; [1973] Supp SCR 1 | Official Supreme Court case page | Review later basic-structure developments |
| Maneka Gandhi (1978) | (1978) 1 SCC 248 | Official Supreme Court judgment PDF | Check subsequent applications of Article 21 |
| K.S. Puttaswamy (2017) | (2017) 10 SCC 1 | Official Supreme Court summary | Add a direct original-judgment link |
| Vishaka (1997) | (1997) 6 SCC 241 | Judgment PDF hosted by Patna High Court | Check relevant provisions and rules under the 2013 Act |
| Shreya Singhal (2015) | (2015) 5 SCC 1; 2015 INSC 257 | Supreme Court docket and citation | Add a direct original-judgment link |
| Asgarali Pradhania (1933) | AIR 1933 Cal 893 | University teaching material (secondary source) | Locate the original AIR report and assess subsequent attempt cases |

## Required full-audit fields
For each decision: exact name, court, date, bench, report citation, material facts, legal issue, **ratio**, current relevance, subsequent treatment, controlling statute, primary judgment URL, checked-on date and reviewer. Do not label a case "verified" without consulting the complete judgment and subsequent law.

## Structural validation of this change
- Compared current source and generated HTML: **264** `CASE:` entries and **264** rendered case boxes.
- Six annotated entries present in both.
- Introductory research checklist present in both.
- Existing anchors and case headings intentionally retained.
- **Not run:** full browser regression suite, automated live-link checks, legal-expert certification or an exhaustive precedent-status audit.

To reproduce the built page, run:
`python3 src/build.py src/content/landmarks.txt landmarks.html`

Review the generated diff before merging.
