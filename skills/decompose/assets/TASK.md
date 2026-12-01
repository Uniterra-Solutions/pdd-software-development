# <ID> — <task title>

| Field | Value |
| --- | --- |
| Task | `<ID>` |
| Class | `construction` \| `verification` \| `migration` \| `removal` |
| Requirement | `REQ-F-…` (functional), or `REQ-A-C-…` / `REQ-A-J-…` (architectural) |
| Depends on | <task id; the verification class also needs a gate> |
| Seam / Flow | `<file:function \| route \| command>` — or `<flow name>` for verification |
| Plan | `<plan-dir>/` |
| PRD | `<plan-dir>/PRD.md` |
| Index | `<plan-dir>/TASKS.md` — the DAG, the register and the trace |

Every path in this file is relative to the repo root.

**Self-sufficiency**: this file plus the PRD sections it quotes are enough to start work, and the file
answers three questions before any code is written — what the task does, why it exists, and how the code
is changed. Where this file and the PRD disagree, the PRD prevails until the main agent rules.

**Boundaries**: write only the files listed in `Files owned`, and do not change the PRD, the index, a
sibling task's files or the files of another task in the same batch. When the spec contradicts itself or
the scope is wrong, stop and report, and the main agent handles the conflict with a dated amendment. Never
weaken a requirement, and never change the contract silently.

**Class boundaries**: construction writes no checks, models or pins; verification changes no production
file; migration changes no behaviour along the way; removal leaves no coexisting artefact. The detailed
spec for each class is `references/task-<class>.md`.

---

## What this task does

<One paragraph: the change a caller, a user or a reader can observe once this task lands. State the
scope boundary in the same paragraph — what this task explicitly does not do.>

## Why this task exists

- **Requirement**: `<REQ-…>` — "<the requirement sentence, quoted from the PRD>"
- **What the requirement protects**: <the business failure this requirement prevents, in the operators'
  words>
- **Why one task**: <why these files form one seam, and why the work is not cut further>

## How it is done

- **Current code**: `<file:line>` — <what happens there today, and the call path that reaches it from a
  real entry point>
- **Design**: <the structure the change introduces — the function, type, module or entry point — where
  the code goes, which existing helper it reuses, and the reason this design wins over the alternative the
  cut rejected. The implementer executes this design rather than choosing it.>
- **Steps** (ordered; each step leaves the tree compiling, and steps that change behaviour leave it green):
  1. <step>
  2. <step>
  3. <last step: the surface reachable from a real entry point>
- **Traps**: <the existing pattern to follow, the helper to reuse instead of writing a second copy, and the
  tempting change that is wrong>

## Files owned

- `<path>` — <what changes in this file>
- `<path>` — <what changes in this file>

## Acceptance

- **Criterion**: `<command>` — <the outcome the command must produce>
- **Fails if**: <what a bad landing looks like, and who discovers it>

---

## Class: construction

- **Flow it feeds**: `<flow>` — which flow the added commands belong to
- **Refusal**: `<refuse class>` — the corresponding behaviour
- **Untouched**: <what will not change; if it invalidates an existing assertion, list it in the report>

## Class: verification

- **Shape**: `A modelling` (serves `REQ-F`) | `B behavioural guard` (baseline / rerun) | `C architecture check`
  (serves `REQ-A-C`; a `REQ-A-J` has no C task)
- **Covers**: `<list of production task ids>`
- **Model files**: `<model path>` — the reference model (A); `<PTEST path>`, `<NTEST path>` — the two
  generated arrays (A; generated from the model, not committed); `<harness path>` — entry, `k`, class
  partition (A / B); `<constraint path>` — constraint script and threshold (C)
- **Budget**: written in the harness file (`k`, class partition, both array sizes, runtime cap per flow)

## Class: migration

- **Source**: <the set to be moved: files, symbols, sections>
- **Target**: <where it moves to; the target structure is the deliverable>
- **Preserved**: <flow ids, constraint names, API surfaces that must be kept>
- **Oracle**: <which existing suite / model / baseline decides equivalence; without one it must not be
  dispatched>
- **Checkpoints**: <which step's state is committed on its own, and the step a re-dispatched run resumes
  from>
- **Performance** (performance-oriented migrations only): <measuring instrument and command, current
  baseline, target budget>

## Class: removal

- **Disappears**: <symbols, files, sections, flags, dependencies, item by item>
- **Replaced by**: <the replacement already in place and covered by verification>
- **Absence proof**: <the command that must report zero references; compilation; dependency graph; link
  check>
- **Dies with it**: <the tests, fixtures, doc sections and config keys that die with it>
- **Guard**: <how to confirm the residue is at zero>

---

## Report format

The report states four things, and a missing item means the task is not complete:

1. Result — construction: what a caller now sees; verification: which branches were walked and what was
   caught (trace, seed, shortest sequence); migration: evidence for each item of the retention list;
   removal: the raw output of the absence proof.
2. The files actually created or modified, item by item against `Files owned`.
3. Where the task departed from this file and why — `none` when nowhere.
4. What could not be delivered within the owned files, and which decision the gap needs; the verification
   class also attaches every production defect found and the seam it names.
