# Law School • US

Import [Law-School.apkg](release/Law-School.apkg) with **File → Import**. The package installs 387 notes and 387 cards. Use the [editable TSV](release/Law-School.tsv) after installing the note type. The [coverage map](release/coverage.csv) links three prompts to each of 129 objectives.

Start with `deck:"Law School • US" tag:layer::course`. Use Browse to suspend other layers or create filtered decks with rescheduling enabled. Each question has one schedule. Switching jurisdictions requires changing the filter, without duplicating shared notes.

| Study set | Search within the deck | Cards |
| --- | --- | ---: |
| Shared coursework | `tag:layer::course` | 279 |
| New York civil practice and fault | `tag:law::us::ny` | 12 |
| California evidence | `tag:law::us::ca` | 12 |
| February 2027 NextGen UBE skills | `tag:exam::nextgen tag:sitting::2027-02` | 84 |

**Try a comparison.** A witness now testifies and can be cross-examined about an inconsistent text message. The message was unsworn. Under the December 2026 federal rule, can it be used for its truth? In California, what further provision should you check?

<details><summary>Compare the authorities</summary>

[FRE 801(d)(1)(A) and its 2026 committee note](https://www.law.cornell.edu/rules/fre/rule_801) remove the former requirement that the earlier statement be sworn at a proceeding or deposition. Other objections remain possible. California [Evidence Code §1235](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=EVID&sectionNum=1235.) expressly requires compliance with [§770](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=EVID&sectionNum=770.) for extrinsic evidence. Check the opportunity to explain or deny, whether the witness remains unexcused, and the interests-of-justice qualification. Search `tag:subject::evidence (tag:law::us::federal OR tag:law::us::ca)`.

</details>

## Course map

The [independent inventory](outline.csv) defines this introductory US selection. The [design brief](../law-school.md) explains the layers. A full map row means that this particular exercise has three retrievals. School syllabi, state enactments and bar outlines are broader.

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

The [NCBE November 2026 scope, pp. 1–5](https://www.ncbex.org/exams/nextgen/content-scope) covers the February 2027 administration. The 84 skills prompts cover **tasks 1–28**, three original exercises per task. Search `tag:task::26` for contract editing. For open answers, grade the operative fact, legal effect and requested output. Equivalent wording is fine. Try the [timed file](practice.md) before reviewing the keys. This selection maps skills only. It makes no claim of complete doctrinal, starred-topic, legacy UBE, MPRE, NYLE or California exam coverage. No substantive exam cutoff was inferred from the course snapshot.

The New York layer cites the CPLR directly. For §1411(b), the question expressly assumes the displayed version governs the action. Check applicability and transition rules before using it elsewhere. The California layer selects topics from the [State Bar Evidence map](https://www.calbar.ca.gov/sites/default/files/portals/0/documents/admissions/Examinations/CBX-Outline-Evidence.pdf), especially hearsay in III. These state examples are independent of the NextGen filter. Confirm the jurisdiction’s actual route and sitting with its [admissions authority](../law-school.md#select-the-exam-and-local-layer). This is study material, with no eligibility or legal advice.

## Maintain and verify

Edit [cards.tsv](cards.tsv), [components.csv](components.csv) and [register.csv](register.csv) together. The register’s date interval records the period this edition uses for study. A one-day interval marks the January 1, 2027 snapshot, without asserting the rule was enacted or expired that day. The December 2026 amendment is explicitly dated. The review owner is a project role. Recheck local and exam authorities before each new sitting. Keep IDs for wording corrections. Use a new ID for an incompatible legal change, document the old ID and suspend obsolete notes in existing collections.

Run `just test` in this folder to check the shipped files, or `just build release-2` and `just test release-2` in a fresh output directory. The [scope check](check_scope.py) reconciles the register, authorities, state cues and all 28 task selections. The shared builder checks the inventory and imports into a disposable Anki collection, then restores edited answers via TSV and compares identities. Source interpretation still requires human review.
