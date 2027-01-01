# Law School

[Download the full Anki deck](release/Law-School.apkg) · [Searchable glossary](release/glossary.html) · [Editable TSV](release/Law-School.tsv) · [Coverage by objective](release/coverage.csv)

Import the package with **File → Import** in Anki. It contains **1,803 notes and 1,803 cards**. The deck keeps its original name, **Law School • US**, so learners can update earlier editions in place. Back up personal edits first. Use the TSV only after installing the note type.

## Start with the vocabulary

The first 472 cards introduce a term and its meaning. Each term returns twice, once in a short problem and once with a distinction or change of facts. For example, a builder promises to install a roof. The builder is the **obligor** for installation. The homeowner promises to pay. Now the homeowner is the obligor for payment. Always identify the particular duty before assigning the role.

Use `deck:"Law School • US" tag:skill::term` in Browse or a filtered deck to study definitions alone. Add `tag:subject::people` for parties and roles or `tag:subject::language` for Latin expressions. To practice all three prompts for one concept, try `tag:objective::core-people.obligor`. Enable rescheduling in filtered decks to carry progress back to the original deck.

You can also download [glossary.html](release/glossary.html) and open the saved file in a browser. Search terms and definitions, select a subject, hide answers or expand **Practice both questions**. Each entry includes its source and an Anki search. Only the external references need an internet connection.

| Study set | Search within the deck | Cards |
| --- | --- | ---: |
| Definitions across all 27 subjects | `tag:skill::term` | 472 |
| Applications | `tag:layer::principles tag:skill::apply` | 472 |
| Comparisons and changed facts | `tag:layer::principles tag:skill::contrast` | 472 |
| US coursework | `tag:layer::course` | 279 |
| New York civil practice and fault | `tag:law::us::ny` | 12 |
| California evidence | `tag:law::us::ca` | 12 |
| February 2027 NextGen UBE skills | `tag:exam::nextgen tag:sitting::2027-02` | 84 |

## Coverage

The [outline](outline.csv) contains 601 objectives with three prompts each. The 472 new concepts in `tag:layer::principles` cover legal language, reasoning, public and private law, dispute resolution, rights, crime, commercial transactions, family, succession, finance, work, tax, competition, intellectual property, privacy, environmental law and professional duties. Use these three filters to study the same 1,416 cards by source.

| Filter | Terms | How to read the answer |
| --- | ---: | --- |
| `tag:track::language` | 179 | Legal English illustrated by US usage. Check local meanings and translations. |
| `tag:track::international` | 146 | Treaties, principles and model texts. Check applicability, parties, reservations and adoption. |
| `tag:track::examples` | 147 | Examples from named legal systems. Check the governing text, forum and date before transferring a rule. |

The [curriculum comparison](crosswalk.csv) links **145 headings** to specific objectives. To find the questions for any row, copy one ID from the objectives column and put `tag:objective::` before it in Browse.

| Reference | What the map checks |
| --- | --- |
| NCBE NextGen UBE | 52 main doctrinal headings in eight subjects, separate from the 28 lawyering tasks |
| Solicitors Regulation Authority, England and Wales | 13 areas plus ethics from the archived Statement of Legal Knowledge |
| Federation of Law Societies of Canada | Seven National Requirement groups on skills, ethics and substantive law |
| German Judiciary Act §5a(2)–(3) | Eight selected themes, including methods, historical foundations and practical skills |
| ALI / UNIDROIT Principles of Transnational Civil Procedure | Principles 1–31 |
| UNIDROIT Principles of International Commercial Contracts (2016) | Chapters 1–11 |
| International Covenant on Civil and Political Rights | Part III, articles 6–27 |

A link identifies a question on the theme. Some links use a comparison drawn from another legal system. A heading may have many subtopics, exceptions and local implementations beyond the exercises here. A **full** row in the coverage file refers only to the stated deck objective. For a course or licensing exam, compare the assigned syllabus and current authorities with these selections.

**Compare standards of proof.** Search `tag:subject::proof` to distinguish the duty to produce enough evidence from the duty to persuade. Compare *preponderance of the evidence* in US legal English with *balance of probabilities* in [Re B (Children), paragraphs 2–4](https://publications.parliament.uk/pa/ld200708/ldjudgmt/jd080611/child-1.htm). Both examples ask whether a fact is more likely than not. Check which standard applies to the particular issue.

## Compare two jurisdictions


A witness now testifies and can be cross-examined about an inconsistent text message. The message was unsworn. Under the December 2026 federal rule, can it be used for its truth? In California, what further provision should you check?

<details><summary>Compare the authorities</summary>

[FRE 801(d)(1)(A) and its 2026 committee note](https://www.law.cornell.edu/rules/fre/rule_801) remove the former requirement that the earlier statement be sworn at a proceeding or deposition. Other objections remain possible. California [Evidence Code §1235](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=EVID&sectionNum=1235.) expressly requires compliance with [§770](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=EVID&sectionNum=770.) for extrinsic evidence. Check the opportunity to explain or deny, whether the witness remains unexcused, and the interests-of-justice qualification. Search `tag:subject::evidence (tag:law::us::federal OR tag:law::us::ca)`.

</details>

## Course map

The following 279 cards form the US coursework selection. The [design brief](../law-school.md) explains how to choose a jurisdiction and exam.

| Course | Cards | Selected decisions |
| --- | ---: | --- |
| Legal method | 24 | Read holdings, research, investigate, advise and draft |
| Civil procedure | 27 | Federal forum, service, waiver, amendment, discovery, judgment |
| Contracts | 30 | Bargain and reliance, model Article 2 formation through cover |
| Torts | 24 | Care, factual and proximate cause, intentional torts, allocation |
| Property | 21 | Possession, recording statutes, co-ownership, estates, easements |
| Criminal law | 21 | Culpability, incomplete offenses, theft, burglary, proof |
| Constitutional law | 18 | Standing, federal power, due process, equality, expression |
| Business associations | 18 | Authority, vicarious liability, partnerships and corporations |
| Criminal procedure | 15 | Stops, privacy, interrogation, counsel and performance |
| Evidence | 30 | Relevance, exclusions, hearsay layers and authentication |
| Professional responsibility | 15 | Competence, authority, confidentiality, conflicts, candor |
| Family law and trusts and estates | 6 each | Apply supplied orders, statutes and instruments |
| Remedies | 9 | Expectation, performance, preliminary injunctions |
| Secured transactions | 15 | Model Article 9 attachment through default |

Use `tag:law::model::ucc` for the Cornell model text and `tag:law::model::aba` for ABA Model Rules. Compare assigned editions and local enactments before applying either. The ABA website was serving an outage notice at review time. The citations use rule numbers and the [ABA Journal’s alternate access page](https://www.abajournal.com/news/article/accessing-the-model-rules-during-the-aba-website-outage). Verify the assigned text for an ethics exam. General classroom formulations use the stated assumptions and linked Wex summaries. They leave jurisdictional splits to the assigned authorities. Federal cases test the cited holdings. Use a current citator before relying on them in practice.

## Exam and local scope

The [NCBE November 2026 scope, pp. 1–5](https://www.ncbex.org/exams/nextgen/content-scope) covers the February 2027 administration. The 84 skills prompts cover **tasks 1–28**, three original exercises per task. Search `tag:task::26` for contract editing. For open answers, grade the operative fact, legal effect and requested output. Equivalent wording is fine. Try the [timed file](practice.md) before reviewing the keys. The exam filter selects skills only. It makes no claim of complete doctrinal, starred-topic, legacy UBE, MPRE, NYLE or California exam coverage. No substantive exam cutoff was inferred from the course snapshot.

The New York layer cites the CPLR directly. For §1411(b), the question expressly assumes the displayed version governs the action. Check applicability and transition rules before using it elsewhere. The California layer selects topics from the [State Bar Evidence map](https://www.calbar.ca.gov/sites/default/files/portals/0/documents/admissions/Examinations/CBX-Outline-Evidence.pdf), especially hearsay in III. These state examples are independent of the NextGen filter. Confirm the jurisdiction’s actual route and sitting with its [admissions authority](../law-school.md#select-the-exam-and-local-layer). This is study material, with no eligibility or legal advice.

## Maintain and verify

Edit [cards.tsv](cards.tsv), [components.csv](components.csv), [outline.csv](outline.csv) and [register.csv](register.csv) together. Keep [crosswalk.csv](crosswalk.csv) aligned with the outline. The [glossary builder](principles.py) checks the three prompts per term, validates the comparison and regenerates the offline dictionary during a build. The register’s date interval records the period this edition uses for study. A one-day interval marks the January 1, 2027 snapshot, without asserting the rule was enacted or expired that day. The December 2026 amendment is explicitly dated. The review owner is a project role. Recheck local and exam authorities before each new sitting. Keep IDs for wording corrections. Use a new ID for an incompatible legal change, document the old ID and suspend obsolete notes in existing collections.

Run `just test` in this folder to check the shipped files, or `just build release-2` and `just test release-2` in a fresh output directory. The [scope check](check_scope.py) reconciles the register, authorities, state cues and all 28 task selections. The shared builder checks the inventory and imports into a disposable Anki collection, then restores edited answers via TSV and compares identities. Source interpretation still requires human review.
