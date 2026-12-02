# The decision record

A decision record states one choice, the alternative it defeated, and the evidence that outlives the plan; an evolution event states the phase change that a group of those choices produced. This file is useful while a plan is being read into history, when a sentence is classified as a decision, a restatement or a work log, and when a register is checked against the plans that fed it.

## 1. What qualifies

A record is worth writing when it would let a reader predict what the project would have done differently, and the test is the **rejected alternative**: if nothing was rejected, nothing was decided.

| Qualifies | Does not qualify |
| --- | --- |
| a technology, library or protocol chosen over a named alternative | "we use TypeScript" (no alternative was considered, or none is recorded) |
| a boundary moved: what the system owns vs delegates | a refactor that preserved every boundary |
| a task class changed: a migration reclassified as construction | "T03 was implemented" (that is a work log) |
| an acceptance criterion replaced, or a gate added/removed | a test added under an existing criterion |
| a scope deleted from the plan, with its replacement | scope deferred to "later" with no successor |
| a pricing, governance or policy position reversed | a position restated unchanged in a new document |
| an architecture constraint declared (`REQ-A-C`) with a check that enforces it | an aspiration nobody checks — a timeline fact |

Two rules keep the register from bloating:

- **A restatement is not a decision**: the same choice restated in plan A, plan B and a design doc is one record whose `restated in` names all three, because three rows for one decision make the graph unreadable and the count meaningless.
- **A confirmation is not a decision**: most plans confirm an approach and change nothing, and those take a timeline entry and no `D` row.

### 1.1 What stays out of the record

- **A plan that produced no decision is named and left out**, because an explicit zero is a finding and silence about a plan is indistinguishable from a plan that was never read.
- **An unreadable plan earns no record**, because broken encoding, binary content or a truncation is a coverage gap that blocks the plan's deletion.
- **A claim with no citation is not a record**: a reason reconstructed from the code is a plausible story with no author, so it is written as `because: unknown` beside the code's `path:line` or not at all.
- **A retelling of the plan is left out**, because "The plan describes a jobs service with streaming and batch modes" is the plan's abstract and the abstract is in git forever.
- **A list of tasks is evidence, not a record**: task ids and their status belong in a record's `source:`, never in the register as a row.
- **A description of the current code is left out**, because a snapshot of the code is wrong as soon as the code changes.
- **An evaluation is not history**: "This was a good decision" is an opinion, and the closest thing allowed is an era's `cost accepted` line, quoted from the plan.

## 2. The record

```markdown
### D004 — task classes derived from the requirement kind, not from the action

- **date**: 2026-11-14
- **subject**: task-classification  # short slug naming the thing decided; two accepted rows may never share one
- **status**: accepted            # accepted | superseded | unknown
- **decided**: each task's class is derived from its requirement's kind (`REQ-F` → construction + verification A;
  `REQ-A` → migration/removal + verification C), not from the verb in the task title.
- **rejected**: classifying by action verb ("refactor" → migration), because the same verb covers both a
  behaviour change and a pure move, so the acceptance object — the thing the class exists to type — stays
  undecided.
- **because**: "The parenthesis in the third column is the real boundary of the classification: `REQ-A` decides
  the acceptance object (the code obeys the architecture), not the action." — `plans/2026-11-pdd-rebuild/PRD.md:118`
- **supersedes**: D002 (task classes by file count)
- **source**: `plans/2026-11-pdd-rebuild/AMENDMENTS.md:7`
- **commit**: `e1eff4b`            # the commit that still holds the evidence after the plan is deleted
- **eras**: E5
```

Field rules:

| Field | Rule |
| --- | --- |
| `id` | `D001`, stable forever: the sequence only grows, so a new record appends an id and never renumbers one. |
| `subject` | a short slug naming *what* was decided (`retry-cap`, `task-classification`), and two **accepted** rows may never share one — that is exactly the conflict rule in §4. |
| `date` | from the file if it states one, else the plan's `last_commit` date, else `undated`, and never a guess. |
| `status` | `accepted` (still governs) or `superseded` (a later record replaces it; name it in `superseded by`) or `unknown` (the plan asserts a choice, the current code disagrees, and nothing records the reversal). There is no `contested` status: a conflict is resolved, not preserved — §4. |
| `decided` | one sentence, present tense, about the project — not about the document |
| `rejected` | the alternative with the reason it lost, because that reason is what makes the record history rather than documentation. |
| `because` | **quoted**, with `path:line`. A paraphrase is not evidence. |
| `supersedes` / `superseded by` | ids, both directions filled in once known |
| `source` | the plan file and line the record came from |
| `commit` | the commit that will still hold the evidence after deletion — the citation of record |
| `eras` | which evolution events this decision caused or belongs to |

### 2.1 The register table in `decisions.md`

The per-record blocks are the evidence and the register is the index a reader scans, with eleven columns in this order:

| id | subject | date | status | decided | rejected | because (quoted) | evidence | source | commit | eras |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `D004` | `task-classification` | 2026-11-14 | accepted | class from requirement kind | class by action verb | "`REQ-A` decides the acceptance object, not the action" | `PRD.md:118` | `plans/2026-11-pdd-rebuild` | `e1eff4b` | E4 E5 |

- **one row per subject** keeps the newest claim (§4), and a superseded claim is `supersedes:` text inside the
  newest row's `rejected`/`because` field, not a second row.
- **`because (quoted)` must contain quotation marks** and a `path:line` (or a commit sha): a paraphrase and an
  empty cell both fail, because neither can be checked against the file.
- **`evidence`** is the `path:line` inside the plan; **`source`** is the plan path; **`commit`** is what still
  resolves after the plan is deleted, and all three are required because they fail in different ways: a wrong
  line, a moved plan, a rewritten history.
- **`date`** is `YYYY-MM-DD` or `undated`, and `undated` rows sort last and lose every conflict (§4).
- The detailed block for each id lives below the table, or in `eras/NN-<slug>.md` when the table grows past a
  screen, because the table is the machine-readable half and the blocks are what a human reads.

## 3. Dating

Three sources carry authority, in this order:

- **A date in the file** — an amendment line, a "Decided on" heading, a changelog entry.
- **The commit that added the passage** — `git log -S '<quoted phrase>' --format='%h %ad %s' --date=short -- <path>` finds when a sentence appeared, which is usually when the decision was made.
- **The plan's `last_commit`** — a lower bound on when the decision existed, never the decision's date.

If none applies, `undated`, because an archive with twelve `undated` records and honest citations is more useful than one with plausible months and no source: the first can be improved and the second cannot be trusted.

## 4. Supersession and conflict — the newest record wins

When two sources decide the same thing differently, **only the newest record survives as a row**, because the archive states the latest position and does not host a debate.

- **Superseded** (the normal case): a later plan changes the earlier decision, one row per subject keeps only the newest, and the replaced claim lives inside it:

  ```
  - **supersedes**: D004 (2026-11-14) "classes by file count" — `plans/2026-09-auth/PRD.md:31`
  ```

  `D004` keeps its id and its row only if it decided something *else* as well; if it decided only this subject,
  it collapses into the pointer, the graph carries a single node, and nothing is lost because `git` holds the old
  text and the pointer names the commit.

- **Conflict** (no plan records which won): the newest claim is the record of record, the older claim is cited
  inside it with the phrase `conflict:`, and the disagreement is reported, because the report is what makes the
  collapse auditable — a reader can check whether the newer plan had the authority to change it, which is the
  one question the archive cannot answer for them.

  ```
  - **conflict**: plans/2026-10-billing/AMENDMENTS.md:12 caps retries at 3 (2026-10-22) while
    plans/2026-10-jobs-v2/PRD.md:71 leaves them unbounded (2026-10-09); newest kept, nothing recorded a reversal
  ```

- **Ordering is by date, and `undated` loses**: an undated claim never displaces a dated one, it is kept only if
  no dated claim covers the subject, it is marked `undated` so a later dated record can replace it, and two
  undated claims on one subject keep the one whose plan has the later `last_commit` with the rule stated.

- **Unknown**: the plan states a decision and the current code does the opposite with no later plan in between,
  so the record carries `status: unknown` plus both citations and is reported, because a decision was made
  somewhere the archive cannot see.

Why collapse rather than keep both: a reader arriving at `decisions.md` wants the rule that holds today and the reason for it, two rows that contradict each other either make the register unusable or make the reader the arbiter, and the older claim is never more than a `git show` away.

### 4.1 A reversal split from its decision

- **A decision and its reversal are one unit of evidence**: the older claim names the alternative and the later one names the reason it lost, so a record that reads only one of them is missing half of its cause.
- **A read boundary drawn between them yields two records that contradict each other in the register**, so the pair reads as two mistakes rather than one reversal and the newest-row rule of §4 has no earlier claim inside the newer record to collapse into.
- **A later plan that cites an earlier plan at `path:line` is the signal that the pair spans sources**, and that citation is what re-joins them.
- **Reading the latest plan's amendments before the earliest plan's PRD judges the old decision by today's understanding**, and it records a reversal that never happened.

## 5. The evolution event

An `E` record is a phase change rather than a release, and it needs a date, a before, an after, and at least one decision:

```markdown
### E3 — verification moved from per-task tests to per-flow modelling

- **date**: 2026-10-30
- **before**: every task carried its own assertion file; the suite grew with the task count
- **after**: one model per business flow, falsified once; tasks are accepted against the flow's model
- **driven by**: D007 (flow as the unit of modelling), D009 (property-based generation over example tables)
- **evidence**: `plans/2026-10-jobs-v2/PRD.md:44`, `plans/2026-10-jobs-v2/AMENDMENTS.md:19`
- **cost accepted**: composition between flows is no longer modelled (recorded in D007's `because`)
```

`before`/`after` are one clause each, because an era with three paragraphs of `before` is a summary of a plan rather than a phase change, and the timeline diagram cannot render it.
