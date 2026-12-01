---
name: review
description: "Use when a finished plan needs an independent verdict."
version: 3.1.1
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, review, adversarial, subagents, dispatch]
    related_skills: [plan, decompose, implement, explain]
---

# PRD review

**The review has one purpose: find the problems that would make the delivered work deviate from the macro
plan the PRD fixed.** A problem here is a place where the delivered behaviour, or the structure the plan
promised, differs from what the PRD states. A place where the code looks unusual is not a problem until
something shows that it changes a promised outcome.

**The review finds those problems by executing something.** A counterexample that breaks a `REQ-F`, a
mutation that makes a check go red, a diff read against the clause it was supposed to satisfy, an entry point
triggered and watched — each of these is evidence. Reading the plan tells the reviewer what to attack, and
reading the plan never yields a finding, because the plan cannot disagree with itself in a way the delivered
code cares about.

**A finding without a reproduction is a suspicion.** The suspicion goes into the `unproven` list with the
experiment that would settle the suspicion, and the suspicion never appears in a verdict. The reviewer is
adversarial: the reviewer tries to break the plan's promises rather than to confirm them.

The review runs four steps: **the main agent reads the PRD and every task file → writes a review DAG →
dispatches two kinds of reviewer along that DAG → synthesises the findings into one report.**

Two kinds of reviewer exist, with different powers and one normative file each: the **test-construction**
reviewer may touch tests (strengthen existing assertions first, add counterexamples second) and reviews
behaviour that has an objective acceptance criterion; the **code-reading** reviewer only reads, and reviews
architecture, migration, removal and subjective judgements.

| File | For whom |
| --- | --- |
| `references/subagent-invocation.md` | the main agent: how to dispatch (which two paths are mandatory) |
| `references/reviewer-test-construction.md` | the test-construction reviewer |
| `references/reviewer-code-reading.md` | the code-reading reviewer |
| `references/finding-schema.md` | both: finding fields, the two axes' evidence requirements, adversarial lists, architecture lists |

Review fixes no code and edits no plan. Once the findings are handed over, `pdd-decompose` opens the findings
as new tasks and `pdd-implement` dispatches those tasks.

## When to use

- The user asks for a review, or an implementation claims completion and needs an independent verdict.
- The change crosses module boundaries, and the existing tests each cover only their own half.
- There are `REQ-A`s (architectural requirements), and the question is whether the code really obeys the
  declared architecture.
- Routing: `pdd-plan` writes the plan, `pdd-decompose` cuts tasks, `pdd-implement` executes, `pdd-explain`
  explains it to a non-engineer.

## Preconditions

- **The main agent reads everything**: `PRD.md`, `TASKS.md`, and **every** `tasks/*.md`. Reading only the
  in-scope task files makes the scope partition a guess and misses cross-task contract conflicts.
- **A target**: branch, commit range, diff, or an explicit module list, extended to the production entry
  points and to the callers of every changed surface.
- **Evidence in place**: the flow's reference model, both arrays with `k` declared, and the recorded mutation
  that made the suite redden (A); the baseline and the rerun comparison (B); the architecture check and the
  injected-violation record (C). A missing item is "unverified", recorded before any code is read.
- **Reviewers receive no hypotheses**: the brief gives paths and the questions to answer, never "I suspect a
  bug here".
- **The output is `<plan-dir>/REVIEW.md`**, built from `assets/REVIEW.md`, because the findings are the next
  phase's input: `pdd-decompose` opens them as tasks, and a finding that lives only in the chat is opened
  from memory or not at all.

## Workflow

### 1. Read the PRD and every task file

The main agent builds this table while reading, and the table is the only basis for cutting scope:

| Task | Class | owned files | `REQ` | where the existing oracle lives |
| --- | --- | --- | --- | --- |

The table shows directly which tasks have objective acceptance (a `REQ-F` flow, verification A/B/C) and
which do not (`REQ-A`, a migration's structural choices, tidying work).

### 2. Write a review DAG

**A unit is one flow or one module**, because findings must be attributable to a specific task and a unit
spanning unrelated seams turns that attribution into a guess. The boundary is in the code rather than a count
of tasks: a unit holding five tasks of one flow is fine, and a unit holding two flows is not.

Two hard partitioning rules:

1. **The `Class`es inside one unit must belong to the same group.** The four classes form two groups: the
   **behaviour group** (`construction`, `verification`) and the **structure group** (`migration`, `removal`).
   A mixed group must be split rather than given to one reviewer to cover both sides.
2. Only after that comes the cutting method: the behaviour group is cut by flow, because a flow's
   construction and its verification describe the same behaviours; the structure group is cut by module,
   because the scope a `REQ-A` quantifies over is the natural boundary.

**Reviewer type is a function of `Class`, not a judgement:**

| Task `Class` | Reviewer | What it reviews |
| --- | --- | --- |
| `construction` | **test construction** | behaviour: whether existing assertions are hollow, counterexamples, boundaries, state transitions |
| `verification` (A/B/C) | **test construction** | the check itself: `k` recomputable, arrays reconciled, matrix complete, bit-comparable baseline, whether the C check bites |
| `migration` | **code reading** | retention list, source→target, old paths, coexistence and deprecation |
| `removal` | **code reading** | absence proof, the tests that die with it, residue |

**The dispatcher looks at `Class` rather than at the `REQ` kind.** When a `REQ-A` is delivered by a
verification C task, the reviewer of that task is test-construction, because whether that C check bites is
one deliberate violation away: inject it, watch the check go red, restore, watch it go green. Code-reading
reviews only the parts with no objective standard: a migration's structural choices, a removal's residue,
architecture declarations with no check, naming and structure.

**A missing or vague `Class`, or a task that looks like it belongs to both classes, is a plan defect:**
the dispatcher stops and reports rather than picking the more convenient type.

**Dispatching code-reading every time is the most common degradation**: it strips counterexamples from every
behavioural task, and counterexamples are the main value of a review.

**Dependencies carry only a nameable mechanism:**

- the same file in two scopes → serialise, with one side writing tests and the other only reading;
- a migration or removal unit depends on the test-construction unit of the flow it protects, because the
  equivalence evidence must be in place first;
- code-reading units have no dependencies between them and can all run in parallel;
- fan-in: the report node depends on every unit.

```mermaid
flowchart TD
  subgraph TC["Test construction (behaviour group: construction/verification)"]
    RT1["RT1 · flow A · T1,T2"]
    RT2["RT2 · flow B · T3"]
    RT3["RT3 · C checks · V1"]
  end
  subgraph CR["Code reading (structure group: migration/removal)"]
    RC1["RC1 · module X · M1"]
    RC2["RC2 · old path · R1"]
  end
  RT1 --> RC1
  RT3 --> RC2
  RT1 --> RP["RP · synthesis report"]
  RT2 --> RP
  RT3 --> RP
  RC1 --> RP
  RC2 --> RP
```

Each unit gets one card: unit id, reviewer type, the scope's task ids, the questions to answer (three to
six, each decidable), and the output format.

### 3. Dispatch along the DAG

Dispatch rules are in `references/subagent-invocation.md`, and the most important rule is that **every brief
carries two paths**:

1. **the task directory** `<plan-dir>/tasks/`, holding this unit's task files, read-only;
2. **the normative file for that reviewer type**, `reviewer-test-construction.md` or
   `reviewer-code-reading.md`.

The brief also carries the base charter `pdd-implement/references/subagent-charter.md` (compile scope,
naming, report format). All three are paths rather than pasted text, because pasting full text rewrites the
contract at dispatch time.

The dispatcher issues one subagent per unit, dispatches the batch and ends the turn without polling. When the
parallelism ceiling is short the dispatcher uses waves, and wave order obeys the DAG's partial order.

### 4. Synthesise the findings

1. **Each finding passes through the main agent once.** For a test finding the main agent reruns the command
   and confirms the red leg and the green leg; for a code-reading finding the main agent points to the
   specific line and the clause it violates, and "reproduction" for a subjective finding means
   identification rather than execution.
2. **Deduplicate by root cause** rather than by number of symptoms: two units reporting the same thing merge,
   with both sides' evidence kept.
3. **Split by axis**: a functional axis and an architectural axis, each its own section, each judged
   separately, never collapsed into one score.
4. **Plan defects get their own section**: a `REQ-A` with no C check, a flow with no model, one `REQ`
   spanning two flows, a migration with no oracle, a removal with no absence proof, a task whose class does
   not match its contents.
5. **List `unproven` separately from proven.**
6. **Write the synthesis into `<plan-dir>/REVIEW.md`** before reporting to the user, and let the chat reply
   summarise the file rather than replace the file.

A plan defect earns its place for one reason only: a plan that makes a promise nothing can check will deviate
unobserved.

## Decision rules

### Verdicts

| Axis | Verdict | Condition |
| --- | --- | --- |
| Functional | pass | every in-scope flow has its decision tables transcribed, `k` declared and recomputable, both arrays reconciled, and no row contradicts the table |
| | pass with findings | failing rows, hollow arrays, or an over-claimed `k` exist, at acceptable severity |
| | fail | one counterexample breaks some `REQ-F` |
| Architectural | pass | every `REQ-A-C` has a check that bites and the code obeys it; every `REQ-A-J` has a clause, a walk covering its scope, and code that matches |
| | pass with findings | the mechanism exists and bites, but there are local violations or uncovered scope |
| | fail | a `REQ-A-C` has no check, a `REQ-A-J` has no clause or no walk, or the code violates the rule it declares |

Any axis failing means the whole fails. A `REQ-A-J` is accepted by a walk, so its verdict carries the words
**judged, not checked** beside it, which stops a reader from taking a reader's judgement for a machine's
verdict.

### The file

`REVIEW.md` carries five sections, and `assets/REVIEW.md` is the shape:

1. the two axis verdicts, each with a one-sentence reason, and a "read this first" paragraph naming the
   finding that decides the run;
2. the proven findings, ordered by severity;
3. the `unproven` risks, each with the experiment that would settle the risk;
4. the plan defects;
5. the unreviewed scope and why — no model, no oracle, tasks excluded by the three-task cap.

Every finding carries four parts, in this order, because a reader acts on all four or on none:

- **what the finding is and how it is classified** — the expected and actual result, the `file:line`, the
  minimal input or sequence, the reproduction command, and the fields that classify it: axis, layer, task,
  requirement, severity and confidence;
- **why the finding violates the PRD** — the PRD sentence quoted verbatim and the requirement id it breaks,
  or the declared architectural rule, because a finding with no clause is a preference;
- **the impact** — what deviates from what the owner approved, who meets the deviation and when, and what the
  deviation costs, stated as a consequence rather than as a severity word;
- **the suggested repair** — the smallest change that closes the finding, the class of task that owns the
  repair, and the command that would show the repair held.

### Repair is out of scope

**Repair is not part of a review.** Once the report is handed over, findings go through `pdd-decompose` to
become new tasks, and `pdd-implement` dispatches those tasks in order. Review dispatches no fixer, changes no
code and edits no plan.

## Pitfalls

- **Reviewing the documents instead of the delivery.** A report listing inconsistencies between the PRD and
  `TASKS.md` is a proofread, and a proofread changes nobody's outcome. The review attacks the delivered code,
  and the plan is read only to know what to attack.
- **Reviewing only the diff.** Defects live in callers, shared state and lifetimes, so the reviewer follows
  the production call chain and reads the other side.
- **Reverting your own verification mutation with `git checkout --`.** A test-construction unit's fix is
  usually *uncommitted* in its worktree, so `git checkout -- <file>` after the red leg restores that file from
  HEAD and silently destroys the fix still to be merged: the tests stay, the production change vanishes, and
  the next gate run reports failures that look like a bad merge. The reviewer copies the file aside first
  (`cp f /tmp/f`) and restores from the copy, and commits anything the reviewer intends to keep before
  mutating the file.
- **Treating the PRD as complete.** The PRD may miss a refusal, a transition or a boundary, and finding the
  missing one is the review's job.
- **Letting a code-reading reviewer write tests, or a test-construction reviewer edit production code.** The
  two sets of powers are the whole of this process, and crossing the line once fails both the evidence and
  the attribution.
- **A brief that pastes the task files but not the type's normative file**, because the reviewer then applies
  its own criteria and the two reports cannot be compared.
- **A hypothesis written into the brief**, which turns the review into confirmation bias.
- **Scope above three tasks, or one unit mixing both reviewer types**, because findings then cannot be
  attributed.
- **Dispatching code-reading every time.** When unsure, sending a read-only reviewer gives up
  counterexamples, and a behavioural task comes back with a "looks reasonable" opinion instead of a test
  that goes red.
- **One unit mixing classes from different groups (construction with migration, say).** The reviewer is
  forced to cover two acceptance objects with one set of criteria and reviews neither deeply.
- **An architectural violation written as a review note.** A violation of a `REQ-A` is a finding.
- **A new test with no owner.** A test attached to no flow or `REQ-F` has nobody to maintain it next round
  and nobody willing to delete it.
- **A report with conclusions but no evidence.** Every finding must be rerunnable by someone else with the
  command pasted into the report, or point to the `file:line` and the clause.

## Verification

> A gate is only a gate while it can fail for the right reason. Before trusting a green run:
> `skill("pdd-report")`, then read `references/gate-discipline.md`.

- [ ] every verdict rests on an executed experiment or on a `file:line` with its clause, and no verdict rests
      on reading the plan;
- [ ] the main agent read the PRD and every task file, leaving a task × class × owned × `REQ` table;
- [ ] a review DAG exists, and every unit has a type, a scope (one flow or one module), its questions and an
      output path;
- [ ] every unit's task `Class`es belong to one group (behaviour/structure), and the reviewer type is looked
      up from `Class` rather than chosen by preference, with no "when unsure, dispatch code-reading"
      exceptions;
- [ ] every brief carried the two paths (`tasks/` directory, the type's normative file), and each path was
      `test -f`'d;
- [ ] the test-construction reviewer strengthened existing tests first, and every added test gives a reason
      why no existing test could express it;
- [ ] every test-class finding was rerun by the main agent, with a red leg and a green leg;
- [ ] every code-reading finding points to a `file:line` and the clause it violates, with subjective items
      marked `unproven`;
- [ ] no reviewer exceeded its powers;
- [ ] `REVIEW.md` exists at the declared path, every finding carries its four parts (what and its
      classification, the clause it violates, the impact, the suggested repair), and plan defects have their
      own section with `unproven` separated from proven;
- [ ] the chat reply summarises `REVIEW.md` rather than replacing the file;
- [ ] unreviewed scope (no model, no oracle, excluded by the cap) is listed;
- [ ] no code was fixed, nothing was committed, no plan was edited.

> Cross-skill references name the sibling skill and the file separately:
> `skill("pdd-decompose")`, then read `references/task-construction.md`. Every sibling is registered under
> this plugin's namespace, so the skill argument always carries the `pdd-` prefix and the path is
> relative to that skill's own directory.

## References

- `references/subagent-invocation.md` — dispatch: the two mandatory paths, the brief's minimum content, the
  dispatch shape, collection.
- `references/reviewer-test-construction.md` — test construction: powers, strengthen before adding,
  assertions must require behaviour, the `k`-audit of an array, red leg and green leg, ownership.
- `references/reviewer-code-reading.md` — code reading: read-only, four kinds of question
  (`REQ-A`/migration/removal/subjective), `clause` mandatory, the order to read in.
- `assets/REVIEW.md` — the findings file: the verdict header, the four-part finding block, the `unproven`
  table, the plan defects and the unreviewed scope.
- `references/finding-schema.md` — finding fields, the two axes' evidence requirements, the adversarial case
  list, the hollow-test audit, the cross-module list, the architecture review checklist.
- `pdd-implement/references/subagent-charter.md` — base charter: compile scope, run only related tests,
  naming, report. The brief carries its path.
- `pdd-decompose/references/testing-methodology.md` — decision tables, `k`, the two arrays and the gates;
  the test-construction reviewer's counterexamples must land inside that regime.
- `pdd-decompose/references/task-construction.md`, `task-verification.md`, `task-migration.md`,
  `task-removal.md` — the four classes' acceptance objects.
