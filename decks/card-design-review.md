# Card design across the study decks

## Release audit · 31 December 2026

The seven original packages contained **33,393** cards at `dd2de8b`. The prior review’s total of 32,794 was stale. Four new legacy cards plus 4,089 cards in two new packages bring the collection to **37,486 distinct notes and cards**. The two optional updates change wording on four existing notes and add zero cards.

| Project | Base → current | Review finding and action |
| --- | ---: | --- |
| ACSM-CPT | 1,025 → 1,027 | Replaced failing build/test stubs, preserved existing GUIDs and added two cases distinguishing cost and schedule barriers. [Objective I.D.K.b](acsm-cpt/coverage.csv) remains partial. The [ACSM outline](https://acsm.org/wp-content/uploads/2024/12/ACSM-Certified-Personal-Trainer-Exam-Content-Outline.pdf) names a “Socioeconomic Model” without enough detail to equate it to a particular theory. |
| AWS Security | 427 → 428 | Added an ECS rotation case to skill 3.2.2. Running tasks keep injected values until replacement. Added shared build and test recipes. |
| CMT | 1,572 → 1,572 | Five short judgments now ask for the decisive condition or result, including the correlation of X and X² and a missing breakout. |
| Series 65 | 1,200 → 1,200 | Ten prompts now ask for an exposure, mechanism or consequence, including trade deficits, equity preferences and average cost. |
| Frontier ML | 1,116 → 1,116 | The optional update replaces three bare binary answers with explanations of sampling error, privacy composition and latency feasibility. |
| Quant trading | 690 → 691 | Added a FIFO cancellation case. Removing 60 shares from 300 ahead leaves 240, so 40 of a subsequent 280-share sale reach the resting order. |
| MCAT and USMLE | 27,363 → 27,363 | The only shared prompt in the base export asks for the A–a gradient in two Steps. The optional update retains Step 1 recall and makes Step 2 compute 105 − 73 = 32 mmHg. The [medical scope audit](mcat-usmle/outline-audit.md) records remaining limitations. |
| [CPA](cpa/README.md) | 0 → 1,504 | Six sections, 22 areas, 112 groups and 670 representative tasks. Added 52 short practice files and six closed-book workpapers. |
| [Mechatronics](mechatronics/README.md) | 0 → 2,585 | Restored 16 missing plots, added 194 schematic and waveform prompts, 191 quantitative models, lab and design practice. |

### Optional text updates

Install the base package first. After any full TSV import, choose **File → Import** for [Frontier ML review-update.tsv](frontier-ml/review-update.tsv) or [MCAT and USMLE review-update.tsv](mcat-usmle/review-update.tsv). Check the model and GUID column. Expect three existing notes or one existing note, respectively. Preview in a disposable profile first, especially if you have made personal edits. Reapplying the base export can revert these wording changes. These files keep the large base releases intact. Fold them into the authoring sources on the next full publication.

### How to reproduce the checks

From the repository root with Python, uv and just installed, run the following. The medical collection takes longer because each answer is edited and restored.

```sh
set -e
python3 deck-builder/scripts/audit_releases.py
uv run --no-project --with genanki==0.13.1 python -m unittest discover -s deck-builder/scripts
for project in decks/*/; do (cd "$project" && just test); done
uv run --no-project --with anki==26.9.4 python deck-builder/scripts/verify_updates.py
```

The audit scanned every exported row for required data, duplicate identities, shared prompts, bare binary answers and coverage references in both directions. Base packages have no orphaned cards or cross-deck GUID collisions. Each project passed Anki package import and TSV update tests in a disposable collection. Both optional updates passed separately. Content review was targeted, including spot checks of case assumptions, cited rules and calculations. These checks cannot certify every factual claim, full professional competence or exam readiness.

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

The base exports contain 118 bare yes/no keys in Series 65, 27 in CMT, three in Frontier ML and 438 in the medical collection. The other five have zero. The Frontier ML update resolves all three. Start with Series 65 cases where the explanation contains the decision the learner should retrieve. Keep a binary decision where acting or declining to act is itself the intended outcome. Check the source before changing a regulatory or safety condition. These counts cover exact, case-insensitive matches after stripping a terminal period.

For a novel example of a familiar skill, change something that can affect the answer. For interchangeable wording, keep one answer key and one schedule. When both directions matter, give each direction its own scheduled card. For a fact with no corresponding objective, practical decision or essential prerequisite, leave it out of the review queue. To evaluate a change, reserve a fresh case, return to it after a delay, and compare accuracy and review time. The [skill’s card patterns](../deck-builder/references/card-patterns.md) link the underlying studies and document the tradeoffs.
