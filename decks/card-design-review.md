# Card design across the study decks

## Release audit · 1 January 2027

The ten base packages contain **39,296 distinct notes and cards**. Seven [applied review packages](#applied-review-packages) add 809 for **40,105 total**. Compared with the 38,295 cards at `15ea03b`, the update adds 1,737 law school, 60 CPA, eight Mechatronics and five ACSM-CPT cards. The [wording updates](#optional-text-updates) revise 587 existing notes without changing the count.

| Project | Original → base package | Review finding and action |
| --- | ---: | --- |
| ACSM-CPT | 1,025 → 1,032 | Replaced failing build/test stubs, preserved existing GUIDs and added seven cases on [readiness, access and source interpretation](acsm-cpt/README.md). [Objective I.D.K.b](acsm-cpt/coverage.csv) remains partial. The [ACSM outline](https://acsm.org/wp-content/uploads/2024/12/ACSM-Certified-Personal-Trainer-Exam-Content-Outline.pdf) names a “Socioeconomic Model” without enough detail to equate it to a particular theory. |
| AWS Security | 427 → 428 | Added an ECS rotation case to skill 3.2.2. Running tasks keep injected values until replacement. Added shared build and test recipes. |
| CMT | 1,572 → 1,572 | Five short judgments now ask for the decisive condition or result, including the correlation of X and X² and a missing breakout. |
| Series 65 | 1,200 → 1,200 | Ten prompts now ask for an exposure, mechanism or consequence, including trade deficits, equity preferences and average cost. |
| Frontier ML | 1,116 → 1,116 | The optional update replaces three bare binary answers with explanations of sampling error, privacy composition and latency feasibility. |
| Quant trading | 690 → 691 | Added a FIFO cancellation case. Removing 60 shares from 300 ahead leaves 240, so 40 of a subsequent 280-share sale reach the resting order. |
| MCAT and USMLE | 27,363 → 27,363 | The only shared prompt in the base export asks for the A–a gradient in two Steps. The optional update retains Step 1 recall and makes Step 2 compute 105 − 73 = 32 mmHg. The [medical scope audit](mcat-usmle/outline-audit.md) records remaining limitations. |
| [CPA](cpa/README.md) | 0 → 1,564 | Six sections, 22 areas, 112 groups and 670 representative tasks. Added 52 short practice files, six closed-book workpapers and [12 scored simulations](cpa/simulations.md). |
| [Mechatronics](mechatronics/README.md) | 0 → 2,593 | Restored 16 missing plots, added 194 schematic and waveform prompts, 191 quantitative models, lab and design practice. The [14-week syllabus](mechatronics/README.md#reference-syllabus) maps all 414 rows. |
| [Law School](law-school/README.md) | 0 → 1,737 | 450 definitions with two exercises each, 279 US course cards, 24 local decisions and 84 NextGen skills exercises. [Source register](law-school/register.csv) and [timed practice](law-school/practice.md). |

### Applied review packages

Install the base deck first. In Anki Desktop, choose **File → Import** for each relevant package below. It adds an **Applied review** subdeck. Search `tag:practice::transfer` within a deck to isolate these new prompts. Each adjacent `extension` directory includes editable sources, a coverage map and its own build and test commands.

| Add-on | Added | Combined | What changed |
| --- | ---: | ---: | --- |
| [ACSM-CPT](acsm-cpt/extension/release/CPT-Applied.apkg) | 45 | 1,077 | At least three prompts per 170 objective IDs. Added intake, clearance, communication and training decisions plus three questions on context. |
| [AWS Security](aws-security-specialty/extension/release/AWS-Applied.apkg) | 70 | 498 | One additional applied decision for each of the 70 SCS-C03 skill IDs. Minimum six links per skill. |
| [CMT](cmt/extension/release/CMT-Applied.apkg) | 203 | 1,775 | Added a case for each of 197 three-card map entries, including 171 numbered objectives and 26 ethics entries, plus six cross-topic exercises. At least four links across all 615 map entries. |
| [Frontier ML](frontier-ml/extension/release/ML-Applied.apkg) | 185 | 1,301 | Added a fifth exercise to each four-card skill across 12 stages. All 250 now have at least five. |
| [MCAT and USMLE](mcat-usmle/extension/release/Medical-Applied.apkg) | 161 | 27,524 | Two questions for a low-count subtopic in each of 31 MCAT science categories, nine short reading questions and 30 exercises per Step. |
| [Quant trading](quant-systematic-trading/extension/release/Quant-Applied.apkg) | 101 | 792 | New scenarios for every four-card skill. At least five linked prompts for each of 138 skills. |
| [Series 65](series-65/extension/release/Series-Applied.apkg) | 44 | 1,244 | Brought 40 previously thin topics to three or more cards. All 262 topic IDs meet that floor. Distinguish FINRA examples from state rules and federal adviser rules. |

**Interpreting these numbers.** A link counts a distinct card within one map entry. Some cards support multiple entries. The CMT map combines topic, ethics and numbered learning objectives. The medical add-on targets test interpretation, screening tradeoffs, longitudinal measurement and follow-up. Its clinical cases revisit prostate cancer, osteoporosis, melanoma and childhood growth, one topic in each system with zero second-objective sequences across all three Steps in the base [system map](mcat-usmle/release/step-system-coverage.tsv). The new exercises do not change the official-outline audit or establish a second complete sequence for any system. The short reading passages give focused inference practice without reproducing the length of full CARS passages.

The [ACSM handbook glossary](https://www.acsm.org/wp-content/uploads/ACSM-Candidate-Handbook.pdf#page=31) defines SEM as social ecological model. The [exam outline](https://acsm.org/wp-content/uploads/2024/12/ACSM-Certified-Personal-Trainer-Exam-Content-Outline.pdf#page=3) instead gives a socioeconomic example. I.D.K.b remains **partial** pending clarification of that wording. Both economic barriers and levels of influence receive practice.

### Optional text updates

Back up personal edits. After importing base packages and any full TSV exports, import the relevant file with **File → Import** and check that the GUID column and existing note type are recognized. Import these updates last. Reapplying the older base text can reverse them. The same cards retain their schedules.

| File | Notes updated | Change |
| --- | ---: | --- |
| [CMT](cmt/review-update.tsv) | 27 | Require the reason for each judgment and supply the decisive rule or observation. |
| [Series 65](series-65/review-update.tsv) | 118 | Ask for the deciding fact or rule and move the existing explanation into the answer. |
| [Frontier ML](frontier-ml/review-update.tsv) | 3 | Explain sample divergence estimates, privacy accounting and service limits. |
| [MCAT and USMLE](mcat-usmle/review-update.tsv) | 439 | Resolve the repeated gradient prompt and require evidence on 438 binary judgments using their existing explanations. |

### How to reproduce the checks

From the repository root with Python, uv and just installed, run the following. The medical collection takes longer because each answer is edited and restored.

```sh
set -e
python3 deck-builder/scripts/audit_releases.py
python3 deck-builder/scripts/check_depth.py
uv run --no-project --with genanki==0.13.1 python -m unittest discover -s deck-builder/scripts
for project in decks/*/ decks/*/extension/; do (cd "$project" && just test); done
uv run --no-project --with anki==26.9.4 python deck-builder/scripts/verify_updates.py
uv run --no-project --with anki==26.9.4 python deck-builder/scripts/verify_collection.py
```

The audit scanned every exported row for required data, duplicate identities, shared prompts, bare binary answers and coverage references in both directions. Base packages have no orphaned cards or cross-deck GUID collisions. Each project passed Anki package import and TSV update tests in a disposable collection. All four update files passed separately. The combined profile check also installed all 17 packages, applied the updates and checked note and card IDs, deck assignments, due values, intervals and review counts. After the updates there were 40,105 distinct exact prompts and no bare yes/no answer fields. Content review was targeted, including spot checks of case assumptions, cited rules and calculations. These checks cannot certify every factual claim, full professional competence or exam readiness.

## Earlier design decisions

The original five-deck review checked each editable export for shared answers and bare yes/no keys, then inspected examples against their learning objectives. A repeated answer can be appropriate when two situations call for the same decision. The examples below record editorial judgments. The counts alone cannot measure learning or certify that every fact deserves review.

| Deck | Cards | Keep and practice | Change made |
| --- | ---: | --- | --- |
| ACSM-CPT | 1,025 | Anatomy labels can support both directions when a definition has a unique name. For movement analysis, the learner needs to infer joint action from a movement. “Isometric” by itself fits many exercises. | The elbow-curl hold now asks what makes the contraction isometric. The knee-extension case asks the learner to infer the principal plane from bending and straightening. See `CPT-0144` and `CPT-0120`. |
| AWS Security Specialty | 427 | Vary the actor, permission or timing in a service decision. Two questions may both correctly yield “task execution role.” Reversing that answer would admit many legitimate examples. | In `SCS-C03-3.2.2-04`, the container can read a secret using its SDK, yet injection fails at launch. The paired case `SCS-C03-3.2.2-03` tests the running application’s role. The determining evidence is who calls Secrets Manager. |
| CMT | 1,572 | Level I explicitly assesses Dow-theory contributors. Keep the attribution concise. For chart and portfolio objectives, give the observations or historical numbers and ask for the inference. | Replaced a second Rhea/book question with a distinction between Dow’s observations and Hamilton’s and Rhea’s later work. Eight bare yes/no prompts now elicit the deciding evidence or quantity, including the missing close in `CMT-confirm-3`. The deck now also has 97 visual questions and 223 worked visual answers. [Chart practice](cmt/README.md#practice-reading-charts). See the [2026 guide, p. 12](https://cmtassociation.org/wp-content/uploads/2025/12/CMT-PROGRAM-GUIDE-2026-1.pdf#page=12). |
| Frontier ML | 1,116 | Preserve formula recall where the formula is the target. Use plotted evidence for skills such as locating a masking violation, explaining a descent trajectory or choosing an operating point under a constraint. | Four short judgments now elicit a mechanism, stage, complexity class or numeric result. The deck includes 360 distinct code-generated figures across 761 cards. Fifty beginner prompts teach learners to read the visual evidence. Worked illustrations follow the answer on 689 cards. The stage-by-stage counts and Anki searches are in the [deck guide](frontier-ml/README.md#visual-math-practice). |
| Series 65 | 1,200 | Preserve the exact legal entity, conditions and effective dates where they determine the answer. Use different numbers or ownership structures for independent application practice. | Four binary prompts now elicit a consequence or recipient. In `S65-II-091` the share count doubles and the investor still owns 2%. In `S65-II-107`, the selling shareholder receives the proceeds from their shares. The 31 visual questions and 147 worked visual answers cover domains I–IV. [Payoff example](series-65/README.md). |
| Quantitative and Systematic Trading | 690 | Each of 138 skills has a mechanism question, an application, an error-diagnosis case and a visual interpretation. Recalling a formula and interpreting a position, timeline or payoff each have their own review schedule. | In `QT-queue-4`, a learner reads the FIFO order queue, applies a 170-share sell and determines how much of their bid remains. Thirty harder objectives add independently graded steps and a fresh chart case. Twelve follow-ups turn a separate calculation from a worked example into its own card. The package has 198 visual questions and 193 worked visual answers. [Course and curriculum](quant-systematic-trading/README.md). |
| MCAT and USMLE | 27,363 | Give each passage question or patient-care decision enough context to stand alone. Application, interpretation and next-step management have separate schedules. | One Step 3 card asks for the neutrophil count in ascitic fluid. Another asks for management after a negative culture with a high neutrophil count. Forty original CARS passages support 223 independently graded prompts. The passage audit also checks for a guessing cue by counting how often the correct choice is the only longest option. [Course and coverage](mcat-usmle/README.md). |

## Priorities for subsequent revisions

Fold the optional wording revisions into future base exports. Recheck clinical guidelines, accounting and tax effective dates and platform-specific service behavior at each release. Use unfamiliar multi-step problems, practical labs and timed exercises alongside spaced recall.

For a novel example of a familiar skill, change something that can affect the answer. For interchangeable wording, keep one answer key and one schedule. When both directions matter, give each direction its own scheduled card. For a fact with no corresponding objective, practical decision or essential prerequisite, leave it out of the review queue. To evaluate a change, reserve a fresh case, return to it after a delay, and compare accuracy and review time. The [skill’s card patterns](../deck-builder/references/card-patterns.md) link the underlying studies and document the tradeoffs.
