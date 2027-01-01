# Law school Anki across jurisdictions

[Download the full deck](law-school/release/Law-School.apkg) · [Glossary and practice](law-school/release/glossary.html) · [Course map and filters](law-school/README.md) · [Timed practice](law-school/practice.md)

Build one course library and select a study set for each **jurisdiction, admission route and exam administration**. A student changing destinations should retain the review history for shared concepts. Put the governing authority on the front of any card where the answer might change.

## Start with the course

| Layer | What earns a card | Example scope |
| --- | --- | --- |
| Vocabulary and comparative principles | Define the term, apply it, then distinguish a nearby concept or vary a fact | [472 terms across 27 subjects](law-school/README.md#coverage) |
| Legal method | Read a holding, distinguish dicta, apply a standard of review, interpret a provision, frame a counterargument | Shared skills |
| First-year subjects | Civil procedure, contracts, torts, criminal law, property, constitutional law, research and writing | Course syllabus, assigned court and year |
| Upper-level subjects | Evidence, professional responsibility, business associations, criminal procedure, family law, trusts and estates, remedies, secured transactions, electives | Professor and authority |
| Exam | Decisions, tested skills and question formats from the applicable published outline | Exam product and sitting |
| Local law | Enacted variations, local procedure, local responsibility rules and separately tested subjects | Named jurisdiction, authority and effective dates |

For each assigned case, write a short rule cue, a fact pattern that turns on the decisive fact, and a changed-fact prompt. Add a case-name card only if identifying that authority matters. Keep the professor’s interpretation distinguishable from binding law. Give model acts, restatements, majority approaches and enacted rules different scope labels. Keep private class notes and licensed question banks out of a public repository.

## Example of a changed fact

Under [Federal Rule of Evidence 801(c)](https://www.law.cornell.edu/rules/fre/rule_801), a customer told the manager, “The aisle is wet.” The manager heard the warning. Assume no exclusion in subdivision (d) applies.

| Front | Short answer | Why |
| --- | --- | --- |
| Under FRE 801(c), a witness repeats the customer’s out-of-court statement solely to prove the aisle was wet. Does it meet the hearsay definition? | Yes. | Its value depends on the assertion being true. Analyze exceptions separately. |
| Under FRE 801(c), the warning is offered solely to show that the manager was put on notice. What changes? | The warning has a nonhearsay purpose. | The manager could receive notice even if the aisle was dry. Other admissibility questions remain. |

Include the facts on each exported front. Give these two decisions separate IDs. A state analogue earns its own card after checking the state provision and controlling cases. Where the rule agrees, link the same card to both objectives only if the cue genuinely fits both.

## Select the exam and local layer

Start with the [NCBE exam directory](https://www.ncbex.org/exams) and [jurisdiction transition table](https://help.ncbex.org/hc/en-us/articles/58760665467419-NextGen-Bar-Exam-Jurisdictions-Date-of-First-Administration-Acceptance-of-Transferred-Scores-and-Jurisdiction-Specific-Components). Check the admitting authority for the actual administration. A state’s first NextGen administration, its acceptance of transferred scores and its local component can differ. Keep legacy UBE, NextGen UBE and state-authored exams in separate maps. Use [the applicable NextGen scope](https://www.ncbex.org/exams/nextgen/about-nextgen) to distinguish recall tasks from tasks that supply reference material.

- **New York** — consult [BOLE admission guidance](https://www.nybarexam.org/Admission/Admission.htm), [New York law course materials](https://www.nybarexam.org/Content/CourseMaterials.htm) and [Court of Appeals Rule 520.9](https://prod.publiccourtofappeals.nycourts.gov/rules/rule/section-5209-additional-requirements-applicants-admission-upon-examination). Track the New York Law Course, NYLE and MPRE separately from the applicable bar examination. Check the route even when transferring a score.
- **California** — use the [State Bar’s exam scope and subject maps](https://www.calbar.ca.gov/admissions/examinations/california-bar-examination/scope-california-bar-examination). Build California distinctions where the map calls for them, plus local essay and performance-test practice. A New York overlay cannot establish California coverage.
- **Outside the US** — begin with the local regulator, qualification route, working language, syllabus and controlling sources. Reuse portable skills only after review. Do not silently import a US rule into a different legal system.

Keep eligibility, deadlines, fees, score transfer, character and fitness and filing requirements in a dated checklist linked to the authority. Recheck before registration and again before the sitting. Use this design guide for study planning. Only the admitting authority can determine eligibility. Example sources checked 31 December 2026.

## Build and maintain the selection

1. Give each rule a stable ID such as `law-fre-801-notice`. Record jurisdiction, court, legal authority and pinpoint, effective interval, last check, exam source, sitting, and review owner in a companion register keyed by ID. Separate the governing-law date from the exam’s testable-law cutoff.
2. Use tags such as `subject::evidence`, `law::us::federal`, `law::us::ny`, `exam::nextgen` and `skill::application`. An illustrative Anki search is `tag:subject::evidence (tag:law::us::federal OR tag:law::us::ny)`. Narrow again using the verified sitting map. Use filtered decks so shared notes keep one schedule.
3. Inventory the outline before drafting. Give school objectives, exam objectives and local requirements separate rows in the [coverage map](../deck-builder/references/exam-decks.md). Flag a missing authority or unresolved split as a gap. Check every local exception with a contrasting fact pattern. Never count an MPRE ethics principle as proof of state professional-rule coverage.
4. On a change, diff the sources, find linked IDs, suspend outdated advice and preserve historical versions for prior sittings. Keep the ID for wording corrections. Use a distinct ID for an incompatible rule and record which version it supersedes. Communicate retirements explicitly because importing a new package leaves deleted notes in existing collections.
5. Pair recall with timed issue spotting, rule synthesis from supplied sources, client counseling, drafting, essays and performance tasks. Score a fresh response against a rubric. Turn each missed decision into a short new hypothetical and retest on an unseen problem.
