# Landmark guide expansion — omitted-case selection

## Scope

Ten established cases already discussed in the subject books were added to the central Landmark Judgments guide. The public guide now contains **274 case entries**. Existing entries, unit anchors and case-index links were retained.

| Case | Subject-book source | Why included |
|---|---|---|
| Maqbool Hussain v State of Bombay (1953) | Constitutional Law I (1.2) | Double jeopardy under Article 20(2) |
| Aruna Ramchandra Shanbaug v Union of India (2011) | Law of Crimes I (1.4) | Historical end-of-life law, qualified by Common Cause and later directions |
| Central London Property Trust v High Trees House (1947) | Contracts I (1.1) | English promissory estoppel |
| Felthouse v Bindley (1862) | Contracts I (1.1) | Silence and contractual acceptance |
| Cundy v Lindsay (1878) | Contracts I (1.1) | Mistake about a contracting party's identity |
| Durga Prasad v Baldeo (1880) | Contracts I (1.1) | Consideration at the promisor's desire |
| Cadila Health Care Ltd v Cadila Pharmaceuticals Ltd (2001) | Torts (1.3) | Passing off and heightened risk of pharmaceutical confusion |
| Caparo Industries v Dickman (1990) | Torts (1.3) | English duty of care, distinguished from Indian law |
| D. Velusamy v D. Patchaiammal (2010) | Family Law I (1.5) | Relationship in the nature of marriage |
| Gaurav Nagpal v Sumedha Nagpal (2009) | Family Law I (1.5) | Paramount welfare of child in custody |

## Editorial principles

- These judgments existed in the subject books and were **missing from the companion guide**. This is not a claim that all other case names absent from the guide should also be included.
- Case notes reproduce the subject-book summaries, add available report citations and link to supporting judicial or secondary materials, explicitly labelled as such.
- English decisions are marked as comparative, not automatically binding in India.
- The Aruna Shanbaug note explains that the later **Common Cause** framework controls current end-of-life practice; later developments through 2026 must be checked.
- Every added case remains **needs_primary_source_review** in the CSV register; inclusion and source citations do not certify current precedential status.
- Before using any case in practice, verify the original opinion, the exact proposition, later treatment and current statutory language.

## Ongoing completeness review

Run `python3 tools/landmark_gap_audit.py` to report case names discussed in the 30 subject books but absent from the guide. It intentionally produces **candidates**, not an automatic set of landmarks. Names are normalized conservatively; editorial reviewers must distinguish alternate spellings, historic names and genuinely different cases.

Run `python3 tools/landmarks_register.py --check` for source/HTML/register alignment, and rebuild after substantive edits with `python3 src/build.py src/content/landmarks.txt landmarks.html`.

## Review limits

The ten additions were selected for pedagogical relevance; an exhaustive comparison of case holdings against original judgments and all later decisions is not complete. The rest of the source books contain additional candidates for future curated batches.
