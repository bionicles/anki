# Card design across the study decks

## Release audit · 1 January 2027

The ten base packages contain **39,450 notes and cards**. Seven [applied review packages](#applied-review-packages) add 845 for **40,295 total**. This release adds **190 cards** to `bb835db` and includes all 587 previously separate wording corrections in the base packages. Import the packages with note updates enabled. Back up personal edits first.

The review compared the shipped coverage maps with the project inventories, checked the reasoning skills for each base CARS passage and examined selected questions for omissions and overlapping wording. For instance, the trading deck already treated failed constituents. The new exercise asks learners to quantify the bias from dropping one. Search `tag:practice::casework` for the 16 additional Mechatronics exercises and 36 new applied review questions.

| Project | Original → base package | Review finding and action |
| --- | ---: | --- |
| ACSM-CPT | 1,025 → 1,032 | Replaced failing build/test stubs, preserved existing GUIDs and added seven cases on [readiness, access and source interpretation](acsm-cpt/README.md). [Objective I.D.K.b](acsm-cpt/coverage.csv) remains partial. The [ACSM outline](https://acsm.org/wp-content/uploads/2024/12/ACSM-Certified-Personal-Trainer-Exam-Content-Outline.pdf) names a “Socioeconomic Model” without enough detail to equate it to a particular theory. |
| AWS Security | 427 → 428 | Added an ECS rotation case to skill 3.2.2. Running tasks keep injected values until replacement. Added shared build and test recipes. |
| CMT | 1,572 → 1,572 | All 27 previously binary judgments now ask for the decisive condition or result, including the correlation of X and X² and a missing breakout. |
| Series 65 | 1,200 → 1,200 | All 118 previously binary prompts now ask for an exposure, mechanism or consequence, including trade deficits, equity preferences and average cost. |
| Frontier ML | 1,116 → 1,116 | The base deck replaces three bare binary answers with explanations of sampling error, privacy composition and latency feasibility. |
| Quant trading | 690 → 691 | Added a FIFO cancellation case. Removing 60 shares from 300 ahead leaves 240, so 40 of a subsequent 280-share sale reach the resting order. |
| MCAT and USMLE | 27,363 → 27,405 | Expanded 27 readings, added 42 questions and separated recall of the A–a gradient from computing it. All 40 base passages cover six reading components. The [medical scope audit](mcat-usmle/outline-audit.md) records remaining limitations. |
| [CPA](cpa/README.md) | 0 → 1,594 | Six sections, 22 areas, 112 groups and 670 representative tasks. Added 52 short practice files, six closed-book workpapers and [18 scored simulations](cpa/simulations.md). |
| [Mechatronics](mechatronics/README.md) | 0 → 2,609 | Restored 16 missing plots, added 194 schematic and waveform prompts, 191 quantitative models, lab and design practice and 16 cases on sensor errors, timing, braking and feedback. The [14-week syllabus](mechatronics/README.md#reference-syllabus) maps all 414 rows. |
| [Law School](law-school/README.md) | 0 → 1,803 | 472 definitions with two exercises each, 279 US course cards, 24 local decisions and 84 NextGen skills exercises. [Source register](law-school/register.csv) and [timed practice](law-school/practice.md). |

### Applied review packages

Install the base deck first. In Anki Desktop, choose **File → Import** for each relevant package below. It adds an **Applied review** subdeck. Search `tag:practice::transfer` within a deck to isolate these new prompts. Each adjacent `extension` directory includes editable sources, a coverage map and its own build and test commands.

| Add-on | Added | Combined | What changed |
| --- | ---: | ---: | --- |
| [ACSM-CPT](acsm-cpt/extension/release/CPT-Applied.apkg) | 51 | 1,083 | Six new cases cover measurement reliability, meaningful change, teach-back and AED access. |
| [AWS Security](aws-security-specialty/extension/release/AWS-Applied.apkg) | 76 | 504 | Six new cases cover certificate renewal, restore validation and recovery targets. |
| [CMT](cmt/extension/release/CMT-Applied.apkg) | 209 | 1,781 | Six new cases cover breakout filters, multiple testing and gap risk. |
| [Frontier ML](frontier-ml/extension/release/ML-Applied.apkg) | 191 | 1,307 | Six new cases cover Brier scores, concept drift, feature leakage and class imbalance. |
| [MCAT and USMLE](mcat-usmle/extension/release/Medical-Applied.apkg) | 161 | 27,566 | Two questions for a low-count subtopic in each of 31 MCAT science categories, nine short reading questions and 30 exercises per Step. |
| [Quant trading](quant-systematic-trading/extension/release/Quant-Applied.apkg) | 107 | 798 | Six new cases cover variable borrow costs, partial fills, survivorship bias and futures convergence. |
| [Series 65](series-65/extension/release/Series-Applied.apkg) | 50 | 1,250 | Six new cases cover tax-equivalent yields, replacement basis and wrap fees. |

**Interpreting these numbers.** A link counts a distinct card within one map entry. Some cards support multiple entries. The CMT map combines topic, ethics and numbered learning objectives. The medical add-on targets test interpretation, screening tradeoffs, longitudinal measurement and follow-up. Its clinical cases revisit prostate cancer, osteoporosis, melanoma and childhood growth, one topic in each system with zero second-objective sequences across all three Steps in the base [system map](mcat-usmle/release/step-system-coverage.tsv). The new exercises do not change the official-outline audit or establish a second complete sequence for any system. The short reading passages give focused inference practice without reproducing the length of full CARS passages.

The [ACSM handbook glossary](https://www.acsm.org/wp-content/uploads/ACSM-Candidate-Handbook.pdf#page=31) defines SEM as social ecological model. The [exam outline](https://acsm.org/wp-content/uploads/2024/12/ACSM-Certified-Personal-Trainer-Exam-Content-Outline.pdf#page=3) instead gives a socioeconomic example. I.D.K.b remains **partial** pending clarification of that wording. Both economic barriers and levels of influence receive practice.

### Optional text updates

The four small TSVs below remain available to learners who only want the earlier wording fixes. Current packages and full TSVs already contain these corrections. The small files omit the new cards and expanded reading passages.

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

The audit checked required fields, mapped IDs in both directions, duplicate prompts and bare binary answers. All 40,295 prompts are distinct under the audit’s text and media comparison. Each package passed import and editable TSV checks in Anki. The correction tests first compare the original package fields with the four TSVs, then simulate stale answers and restore them. A separate upgrade from `bb835db` preserved all 40,105 prior note and card IDs, deck assignments, due values, intervals and review counts, including a simulated review in each package. Reimporting the 17 packages a second time left the inventory unchanged.

Content checks sampled examples and sources. The counts measure practice against the listed objectives. They cannot establish complete professional competence, local legal coverage or exam readiness.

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

Recheck clinical guidelines, accounting and tax effective dates and platform-specific service behavior at each release. Use unfamiliar multi-step problems, practical labs and timed exercises alongside spaced recall.

For a novel example of a familiar skill, change something that can affect the answer. For interchangeable wording, keep one answer key and one schedule. When both directions matter, give each direction its own scheduled card. For a fact with no corresponding objective, practical decision or essential prerequisite, leave it out of the review queue. To evaluate a change, reserve a fresh case, return to it after a delay, and compare accuracy and review time. The [skill’s card patterns](../deck-builder/references/card-patterns.md) link the underlying studies and document the tradeoffs.
