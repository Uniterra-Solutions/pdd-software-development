# What counts as a plan

A plan is whatever an earlier session left behind about a change: a requirement, the tasks it declared, its amendments, sometimes only a proposal. This file is useful before a directory is read as history, because the format tells a reader what kind of evidence to expect and the signals tell them what to leave alone.

## 1. What counts as a plan

A **plan** is a directory of plan artefacts, usually written by the planning skill; an older directory may also carry a `TASKS.md` cut:

| Artefact | What it contributes to the archive |
| --- | --- |
| `PRD.md` | the requirement as stated at the time: the behaviour, the boundaries, the `REQ-F`/`REQ-A` split |
| `TASKS.md` | the order of the work and its gates: what the plan believed had to happen first |
| `tasks/*.md` | evidence for what each task actually owned — rarely a decision, often the citation for one |
| `AMENDMENTS.md` | **the richest file in the archive**: dated amendments are decisions with a reason attached |
| `DESIGN.md`, `NOTES.md`, `*-proposal.md` | a plan in all but name when they sit in a plan directory |

### 1.1 Formats are not a filter

Plan artefacts in a real repository come in every shape, and the older ones are exactly what an archive is for: a `.plan/` directory holding loose documents, a single `docs/plan/2025-q3.md`, a `PROPOSITIONS.md` with proof pairs, a `FREEZE.md` and a directory whose `TASKS.md` predates the current schema are all **in scope**, because the format classifies how the evidence reads and never excludes a directory from being history:

| `format` | What it looks like | How to read it |
| --- | --- | --- |
| `current-pdd` | `PRD.md` + `REVIEW.md`, or the earlier `TASKS.md` + `tasks/` + `AMENDMENTS.md` | as the workflow defined it when the plan was written |
| `legacy-pdd` | propositions, proof pairs, test sites, freeze lists, numbered task groups, `SPEC*.md` | by what each document asserts, not by the schema it half-follows |
| `ad-hoc` | a plan in all but name: `notes.md`, a proposal, a decision memo | quote the sentence that states the choice |
| `unknown` | unreadable, truncated, binary, or an empty directory | report it; a coverage gap |

Three rules follow from this, and they are what keeps the archive honest when the old schema is unfamiliar:

- **Read for assertions, not for structure**, because an old-format document may have no "Decision" heading and the decision is the sentence that says what will be done and what will not.
- **Map its concepts without importing its vocabulary**, because a proposition is a claim about behaviour, a proof pair or a test site is an acceptance decision, and a freeze list is a scope decision, while the register speaks the current taxonomy either way.
- **Record the format beside the plan**, because a reader who knows `legacy-pdd` will not expect the citations to look like today's.

## 2. Signals that a directory is not a plan

Even when it holds a `PRD.md`, a directory is excluded from history on three signals:

- **It is the current, in-flight plan**: `TASKS.md` lists unfinished work or the working branch names one of its task ids, and its task contracts still cite it.
- **It is a template or an example**: `assets/PRD.md`, `templates/` or a fixture tree under `tests/` is a pattern a test reads rather than a change anyone made.
- **It is a vendored copy**: `node_modules/`, `vendor/` and `third_party/` hold someone else's history.

An in-flight plan and a template are excluded deliberately rather than by accident, because the first is current work and the second is a fixture that other work depends on.

## 3. What no inventory can tell you

- **Plans that were never committed have no dates and no history**, and deleting one is irreversible because git cannot recover it.
- **Plans that predate the repository** start the record at the first commit, so "since the records begin" is a stated limit rather than total coverage.
- **Decisions made in chat, in a review or in a meeting have no artefact and no evidence**, so they are out of scope, and mentioning one in the archive requires a citation the archive does not have.
- **Whether a plan was superseded** is not readable off the order: a later plan that neither cites the earlier one nor amends it may be a parallel branch rather than a successor, and the record then says `relationship unknown`.
