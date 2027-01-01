# US CPA • January 2027

Import [CPA.apkg](release/CPA.apkg) through **File → Import**. Use the [editable export](release/CPA.tsv) only after installing the note type. Back up existing collections before bulk updates. [Coverage by group](release/coverage.csv) · [Authoring cards](cards.tsv) · [Required groups](outline.csv)

The 1,594 original prompts span **all six sections, 22 areas and 112 lettered groups** of the [AICPA blueprint effective January 1, 2027](https://www.aicpa-cima.com/resources/article/learn-what-is-tested-on-the-cpa-exam). For the usual exam path, study the three Core sections and your chosen Discipline. All three Disciplines are included. Use Anki’s Browse search to select or suspend sections.

| Section | Areas, in blueprint order | Groups | Task rows | Cards | Search |
| --- | --- | ---: | ---: | ---: | --- |
| AUD | Ethics, planning and risk, evidence, reporting | 27 | 147 | 314 | `tag:section::AUD` |
| FAR | Statements, balance sheet accounts, transactions | 22 | 113 | 266 | `tag:section::FAR` |
| REG | Ethics and procedure, business law, property, individuals, entities | 23 | 105 | 270 | `tag:section::REG` |
| BAR | Business analysis, advanced reporting, state and local government | 16 | 112 | 271 | `tag:section::BAR` |
| ISC | Systems and data, security and privacy, SOC engagements | 8 | 95 | 222 | `tag:section::ISC` |
| TCP | Personal planning, entity compliance, entity planning, dispositions | 16 | 98 | 251 | `tag:section::TCP` |

The original 521 cards remain. [The task index](tasks.csv) links **670 additional prompts** to individual representative task rows. Another **313 questions in 52 short practice files** ask for several decisions from the same facts. Use `tag:file::bankAster` for reconciliation, `tag:file::lossCedar` for loss limitations or `tag:practice::file` for all files. Work through the [six closed-book workpapers](workpapers.md) separately, one per section.

**[Eighteen timed simulations](simulations.md)** add 90 decisions across the six sections. Work the first file for your section before reviewing its cards. Save the other two for fresh attempts. The third set covers purchase cutoff, treasury stock, partial wash sales, step acquisitions, interface controls and related-party losses. Each file has three exhibits, five outputs, a scoring key and source locators. Search `tag:practice::simulation` or `tag:simulation::FAR2`. These are task-based exercises, shorter than a full exam. Reimport the package with updates enabled to add the new IDs.

Begin with `tag:track::core`. Select `tag:practice::case` for one applied problem per area or `deck:"US CPA • 2027" tag:type::calculation` for quantitative practice. The group tag `tag:objective::FAR.III.C` finds customer contracts. Work out the journal entry or amount before revealing the answer.

**Example.** An annual service costing $600 is prepaid on October 1 and transfers evenly. By December 31 three months have been earned. Revenue is $150, leaving $450 in the contract liability. Try changing the start date and rebuilding the roll-forward on paper.

## What coverage means

The [group inventory](outline.csv) follows the [2027 blueprint](https://assets.ctfassets.net/rb9cdnjh59cm/71s84dkfo3KEsoLlz4vv6G/c4c2a547b9c16f737b75e5e465031d3c/2609-168676_PA_Pipe_2027_CPAExam_Blueprints_Final.pdf). The group ID joins the section, Roman area number and letter. Each [map row](components.csv) names the retrieval focus and links at least three questions. A full row means that group has direct practice. The task index uses printed page labels and one-based row numbers from top to bottom, skipping headings. For example, `tag:blueprint::AUD19.11` identifies the eleventh marked task on AUD19. Skill tags follow the blueprint’s columns, with 248 remembering and understanding, 322 application, 94 analysis and 6 evaluation targets. Try `tag:practice::blueprint tag:target::analysis`. [The checker](check_tasks.py) validates page counts, distinct IDs, tags and group links.

**Limits.** A linked exercise tests one facet of its row. A broad task may require several tools, exceptions or tax forms. A short prompt cannot establish performance on a full workpaper. Repeated cases emphasize selected difficult calculations, so card frequency differs from exam weights. Use the [AICPA sample test](https://www.aicpa-cima.com/resources/article/get-familiar-with-the-cpa-exam-by-practicing-with-our-sample-tests) and fresh multi-document simulations alongside this deck.

US GAAP and US federal taxation apply unless the prompt specifies otherwise. Short source locators identify the standards and rules to check. Consult [FASB](https://asc.fasb.org/), [GASB](https://www.gasb.org/), [PCAOB](https://pcaobus.org/oversight/standards/auditing-standards), [AICPA](https://www.aicpa-cima.com/), [IRS forms](https://www.irs.gov/forms-instructions), [Title 26](https://www.law.cornell.edu/uscode/text/26), [the model UCC](https://www.law.cornell.edu/ucc) and [NIST](https://www.nist.gov/cyberframework). Case-specific amounts are illustrative. Model business law examples may differ from local enactments. Before another sitting, check AICPA’s new-pronouncement policy and notices, including the H.R. 1 and QC 1000 notices. Reconcile amended sections, applicable form years, thresholds and effective dates. This is an independent study aid, with no publisher endorsement or individual tax advice.

## Rebuild

Edit `cards.tsv` and `components.csv` together. Preserve existing IDs. Compare the independent `outline.csv` with the target edition before changing its minimums. From this directory, with Python, uv and just installed, run `just test` against the shipped release, or `just build release-2` then `just test release-2`. Use a fresh directory. Both commands use the repository’s shared builder.

The simulation fronts use a common title and exhibits followed by ◆ and an individual question. After editing, run `python3 simulations.py --write` to refresh the printable workpapers. Build and test both check the keys against the source cards.
