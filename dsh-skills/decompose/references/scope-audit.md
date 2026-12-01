# Pre-handoff audit — scope, acceptance, boundary

The audit runs after the cut is finished (task files written, DAG drawn) and before handoff to
`pdd-implement`. The audit's object is the cut rather than the PRD, and the audit asks three questions per
task: evidence only, and no rewrite.

The audit exists because a wrongly cut task is invisible to its author — the cut was made from the same
understanding that produced the error — and expensive to its reader, because the mistake surfaces during
implementation after the work behind it is sunk. A fresh reader with the class's acceptance criterion in
hand catches the mistake in minutes.

## 1. Grouping by seam

- The main agent builds the boundary list first: every pair of tasks that shares a file, a flow, a gate or
  an observation. Gate nodes are not tasks and are not audited, but a task hanging under a gate shares a
  boundary with the gate.
- One auditor reads one boundary, with the tasks on both sides of the boundary read together. A task on
  three boundaries is read by three auditors, which is correct, because the task can break any of them.
- Migrations, removals and the tasks carrying a `REQ-A-J` walk are audited unconditionally.
- Construction tasks that share nothing are sampled: one auditor reads any of them, the main agent chooses
  which, and the ledger names the sample. The report calls the sample a sample.
- The main agent writes the partition into the run ledger as actual ids (`A1: T1 T2` — seam: `guard.ts`;
  `A2: M1 R1` — seam: the old path), so the coverage claim in the handoff report becomes a comparison
  rather than an impression.

The rule has no target number, and adding one would defeat the rule: an auditor assigned "three tasks"
reads the seam only if the seam happens to be inside the slice, and reports zero findings if the seam is
outside the slice.

## 2. The brief

The brief hands paths, never pasted bodies, for the same reason the implementation brief does: a second
copy of the contract drifts.

```
role:        auditor. Read-only: you may not create, edit or delete any file in the repo or the plan.
repo:        <repo path>                       ← read-only
PRD:         <plan-dir>/PRD.md
contract:    <plan-dir>/TASKS.md               ← DAG, register, trace matrix, waves
task dir:    <plan-dir>/tasks/                 ← read any of it; audit only your slice
your slice:  <ids>                             ← one seam, both sides of it
neighbours:  <ids, read only>                  ← audit only the seam across the group boundary
rules:       references/task-splitting.md, references/ownership-rules.md,
             references/task-<class>.md       ← read-only, the criterion for each class
questions:   scope, acceptance, boundary (see §3) — nothing else
prohibit:    editing any file; re-cutting; inventing tasks; proposing a different DAG;
             style, wording or naming preferences
report:      the table in §4, raw output only; if a slice is clean say so in one line
```

The main agent runs `test -f` on each path before dispatch. If a task file changes while the audit runs,
the finding may describe a version that no longer exists, and the main agent reproduces every finding
against the file on disk anyway, so the check belongs at reproduction rather than in a recorded hash.

## 3. The three questions

### Scope

- Does the file answer the three questions — what the task does, why the task exists with the requirement
  quoted, and how the code changes against `file:line` — or does the file hand the implementer a purpose
  and a file list?
- Does the design settle the questions the implementer would otherwise answer — where the code goes, which
  existing helper it reuses, how the entry point is reached — or does the file say "read the code and
  decide", which is a missing design rather than a scope?
- Is there exactly one purpose, stated as an observable outcome rather than an internal structure?
- Is the owned set minimal **and** sufficient: does every file serve that purpose, and is every file the
  work needs actually in the set? A missing file turns into a mid-run stop, and an extra file is a second
  task hiding inside this one.
- Does any file appear in two tasks' owned sets? Two writers on one file is a defect in the cut rather than
  a merge problem to be solved later.
- Does the class match the action the file describes? A move written as "create the new module" is a
  construction task wearing a migration's name, and a deletion written as "write a cleanup script" leaves
  the old thing surviving.

### Acceptance

The criterion must be the one its class demands, and the criterion must be decidable by a command the task
names:

| Class | The criterion must read | Red flag |
| --- | --- | --- |
| construction | this purpose is observable from `<real entry point>` via `<command>` | "the module exists", "tests pass", a purpose only reachable from a unit test |
| verification A | reference model at `<path>`, `k` declared and recomputable, PTEST and NTEST at `<paths>`, every row's expected class named | an array with no `k`; a `k` lower than the table's longest conjunct; a row expecting "an error" |
| verification B | baseline recorded at `<path>` **before** the change, rerun by `<command>`, compared bit for bit, **plus one perturbation that must make the comparison fail** | a baseline with no timestamp relative to the change; "behaviour unchanged" with no comparison; no perturbation step — a comparison nobody has seen fail |
| verification C | rule `<quoted REQ-A>`, check at `<path>`, green before the change, still green after, deliberate red recorded | "the check passes"; no injected-violation step; no phase-two emptiness for a rule already violated |
| migration | oracle `<path/command>` and retention list; source set → target set; old path removed or expiring | no oracle; a retention list of one item; "behaviour preserved" |
| removal | absence proof (`grep`, compile, dependency graph) prints zero; the tests that die with it are deleted | "removed"; references to a caller still present; tests left behind |

The auditor also asks whether a numeric quota acts as the criterion anywhere (a file cap, a step cap, "no
more than N lines"), because a criterion of that shape is satisfiable by mutilating the work.

The auditor also asks whether the only observable is something the command **produces** rather than
something the command **decides** — a file it writes, a report it prints, an exit code from a tool nobody
has seen fail. "The command wrote `out.json`", "the module is present" and "the checker is green" are all
satisfied by the artefact existing, so the criterion must name what would make it red.

### Boundary

- Are the declared dependencies sufficient, and can the task be started with exactly those parents
  accepted?
- Do the dependencies point the right way (nothing upstream of its own prerequisite, no cycle, no
  construction task depending on its own verification)?
- Does any seam straddle two tasks, so that neither task can be accepted alone? That straddle is one task
  split in two, or two tasks that must be one group with a declared coupling.
- Is a shared file — registry, barrel, route table, fixture set, manifest — owned by nobody? That file is
  the dispatcher's shared prerequisite, and the cut must say so.
- Is the gate satisfiable on this graph (who feeds the gate, and whom the gate releases)?

## 4. Finding table

| # | task | question | clause violated (quoted) | evidence | smallest fix |
| --- | --- | --- | --- | --- | --- |
| F1 | `T03` | acceptance | "the handler is covered by tests" | task file §Acceptance; class is construction | restate as the CLI command whose output is observed, or reclassify as verification |
| F2 | `M02` | scope | "moves auth/* into core/auth and drops the legacy flag" | `TASKS.md` register row `M02` | split: move (M02) and flag removal (new removal task, parent M02) |

Four rules govern the table:

- **quote, never paraphrase** — the sentence in the task file, or `file:line` in the code, because a
  finding whose evidence is a summary cannot be reproduced and will be rejected;
- **one row per defect**, naming the smallest affected id; a finding that would require re-cutting the plan
  is still reported against an id, and the re-cut belongs to the main agent;
- **no style, wording or naming findings**, because they cost a round trip and buy nothing;
- **a clean slice is a finding of zero rows**, reported as `tasks read: T04 T05 V01 — 0 findings`.

## 5. What the main agent does with the report

1. **The main agent reproduces each finding** — opens the file, checks the quoted clause, runs the command
   if a finding names one — because subagent reports are not acceptance in this step either.
2. **The main agent adopts** a finding by dated amendment on the affected task: id kept, the amended
   clause written, and the DAG, register, waves and trace matrix refreshed to match.
3. **The main agent rejects** a finding with the reason recorded next to the finding ("reproduced: the
   entry point is not reachable from the CLI, only from the test harness"; "not reproduced: the file is in
   `Files owned` line 12"). A rejected finding is evidence too, because the rejection says the auditor's
   reading of the criterion was wrong.
4. **The main agent re-audits only the amended tasks.** Their ids go back to a smaller audit round, and
   the untouched tasks do not, because nothing about them changed.
5. **The main agent records the audit in the handoff.** `TASKS.md`'s dispatch section or the run report
   carries the number of auditors, the slices, the finding count and the disposition of each finding, so
   `pdd-implement` never has to ask whether the cut was audited.
