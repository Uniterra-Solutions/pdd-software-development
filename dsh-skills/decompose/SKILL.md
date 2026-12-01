---
name: decompose
description: "Use when a PRD must become typed, dispatched tasks."
version: 7.4.1
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, planning, decomposition, subagents, mermaid]
    related_skills: [plan, implement, review, explain]
---

# PRD task decomposition — four classes of task

A cut has one purpose: a subagent that never saw the conversation opens one task file, can say from
that file what the task does, why the task exists and how the code changes, does the work, and is
accepted by a command the file names, with no question asked and no judgement invented. The index
and every task file serve that purpose, and content that does not change what the executor does or
how acceptance is decided is deleted from both.

`pdd-decompose` cuts a PRD into four classes of task and lays out the dispatch order that converges
fastest. Each class carries its own authoring rules, and this file covers only splitting, classifying,
ordering and acceptance.

The PRD states the macro direction: what the business does, with no implementation in it. The cut states
the micro plan: for each behaviour the PRD names, the files that change, the seam that carries it, the
design of that change and the order the work lands in. The cut writes that plan against the code as the
code exists, so a design statement in a task file cites the `file:line` the reconnaissance established,
because a design nobody checked against the tree is a guess the executor pays for.

**The design is settled in this phase.** A task file that leaves the implementer to choose where the code
goes, which existing helper to reuse or how the entry point is reached has not been designed, and the cut
is not finished. The main agent settles those choices from reconnaissance evidence and records the chosen
design beside the alternative the cut rejected.

| Class | Definition | Deliverable | Authoring rules |
| --- | --- | --- | --- |
| **construction** | Adds an observable behaviour that did not exist | The new behaviour is usable | `references/task-construction.md` |
| **verification** | Models and falsifies; runs the same oracle before and after; or turns a structural constraint into an executable check | Model, baseline, architecture check, comparison result | `references/task-verification.md` |
| **migration** | Moves production code, tests and docs without changing behaviour | The new structure is in, the old structure is gone | `references/task-migration.md` |
| **removal** | Makes production code, tests, docs, a flag or a dependency disappear | Something does not exist | `references/task-removal.md` |

One task has exactly one class, and a mixture splits into two tasks, because the acceptance objects
differ: behaviour, equivalence, architecture compliance, or non-existence. Moving files while changing
behaviour and deleting code while adding tests are both mixtures.

The task class is derived from the requirement's kind, and `pdd-plan` writes that kind into every
requirement:

| Requirement | Acceptance object | Tasks |
| --- | --- | --- |
| **`REQ-F` functional requirement** | The behaviour becomes falsifiable once modelled | construction + verification A (modelling) |
| **`REQ-A-C` constraint** | The code obeys §5's stated rule, decided by a command | migration/removal + verification C (architecture check); **if the rule's deliverable is a new structure (a new shared module, a new seam), a construction task owns that structure, and the C check still answers acceptance** |
| **`REQ-A-J` judgement** | The code matches a structural position no predicate decides | migration/removal, accepted by a recorded walk against the rule — **no C task**; the walk names the files read and the arrangement that would make the rule false |

The parenthesis in the third column marks the real boundary of the classification, because `REQ-A`
decides the **acceptance object** (the code obeys the architecture) and not the action. An architectural
requirement saying "this layer takes its facilities through one entry point only" lands as a construction
task that builds the entry point plus a C check answering "nobody bypasses it", because the construction's
purpose is "this module exists" and the C check's purpose is "every spec file goes through it". A cut that
writes that situation as a "refactor" produces a task with no source and no retention list.

The construction column of the trace matrix can therefore hold both `T03` and `— (behaviour already
exists)`, because the first is a new module and the second is "this plan only models existing behaviour".
A reader must recognise both at a glance, so the cut does not use the same symbol for the two.

Performance work goes through `REQ-A`, because only a structural change produces an order-of-magnitude
gain. The acceptance of performance work carries two claims — the metric enters its budget, and the structural rule that
produced the improvement holds — and a C-shaped check answers both, where a behavioural test could answer
neither.

Verification therefore has three shapes: **A modelling**, **B behavioural guard (baseline → change →
rerun unchanged)** and **C architecture check (rule becomes pass/fail)**. A `REQ-A-J` adds none of the
three, because the walk in its migration task's report accepts the judgement, and the dispatcher reads
that walk and `pdd-review` reads the walk when the user asks for a review.

**The cut uses no numeric quotas.** Task size is a judgement: one task is small enough that one subagent
finishes it in one pass and, on failure, can be named as the culprit, and one task is large enough to
split when it needs two seams to describe or delivers two independently shippable results. A "file-count
cap", a "step cap" and a "line cap" each get played up to as a quota, and a split produced that way costs
more than a coarse one.

## When to use

- A PRD spans several behaviours, files or subagents.
- The work needs parallel dispatch and a declared dependency order.
- The user names PDD decomposition, or asks for a task breakdown, DAG, work plan or subagent allocation.
- Handoff: a single-behaviour change one implementer can finish from the PRD alone belongs to
  `pdd-implement`.
- The cut is finished and about to be handed off, and the cut still has to survive the scope/acceptance
  audit (§8) before `pdd-implement` may execute the cut.

## Preconditions

- `PRD.md` is in hand, because it carries the business behaviour and `pdd-plan` v2 carries no flags,
  schema keys or file paths.
- The index output is `<plan-dir>/TASKS.md` (from `assets/TASKS.md`), and the task files sit in
  `<plan-dir>/tasks/` (from `assets/TASK.md`).
- A task's body exists in exactly one place, because two copies drift and the subagent follows whichever
  copy it read last.
- Nothing is frozen: a task file describes how the work lands now, and when the measured repo contradicts
  the file, the main agent revises the affected tasks with a dated amendment, keeps the id and keeps
  going.
- Nothing is dispatched with an unanswered question: the main agent settles every choice one option wins
  and records the ruling, and the main agent puts every choice with no clear winner to the user before
  dispatch.

## Workflow

### 1. Read the PRD, classify first

The classification starts with the requirement's kind. A `REQ-F` describes behaviour, so the main agent
asks "which class of action does this need", and a `REQ-A` describes structure, so the main agent asks
"which structural change delivers it, and which check decides it". One table answers both questions:

- The behaviour does not exist yet → construction
- The behaviour must become checkable → verification
- Behaviour unchanged but the structure must change → migration
- Something must disappear → removal

The main agent reads the whole document and does not summarise the detail away, because later tasks quote
the original ids and text. One `REQ` may need several classes of task (a new behaviour plus the deletion
of the old path), and the cut writes both into the trace matrix.

### 2. Reconnaissance (read the code, read-only)

The main agent dispatches read-only reconnaissance subagents with `subagent`, one subagent per area,
and each brief demands `file:line` evidence rather than opinion. A reconnaissance report covers six
things:

- each behaviour's entry point → call chain → production seam;
- the real data owner and the state transitions, caches and mirrors included;
- existing tests and the commands that run them, and what each test pins;
- **what will be moved or deleted**: the referrer list, tests, doc passages, flags and dependencies;
- coupling, shared mutable state, ordering and atomicity, and migration risk;
- files that must change, files that must not be touched, and conflicts with the PRD.

Reconnaissance exists so the design is written from the tree rather than from memory, and every
`file:line` a task file cites comes out of this step. Reconnaissance is read-only: no repo edits, no
commits, and no build that mutates artifacts. The main agent verifies every `file:line` the main agent
quotes while synthesising the report.

**Greenfield plans** have no `file:line` to quote, so the trace matrix's current-state column says
`absent` and the seam is the file or route this plan declares. A greenfield plan has no migration task
and no removal task.

### 3. Trace matrix

The trace matrix carries one row per `REQ`:

`REQ | kind F/A | behaviour or structural rule | current state (file:line) | production seam | task classes needed`

A `REQ` with no findable seam is a PRD gap, and the main agent never invents a seam to close one. The main
agent closes the gap by the first of these routes that applies: the main agent decides the gap where one
option clearly wins, and records the ruling in `AMENDMENTS.md` with the reason the alternative lost; the
main agent sends the `REQ` back to `pdd-plan` where the gap is a missing requirement; the main agent asks
the user where two options split on a trade-off only the business owns, and the main agent waits for the
answer.

A surface the product needs but no `REQ` covers goes into `AMENDMENTS.md` (conflict, evidence, ruling,
affected ids), with a `REQ` id appended at the end of that flow and the PRD and its requirement list
updated to match. `AMENDMENTS.md` records decisions the main agent made, never questions the main agent
parked, because a cut dispatched with an unanswered question turns the implementer's guess into a
requirement nobody agreed to.

**Test facilities are surfaces too.** When the plan adds several spec files, the main agent establishes
first which fixture set those files share (fake transport, output channel, scratch config directory, seed), and
when the PRD has no requirement covering that shared set, the main agent does not let each verification
task build its own — that copies the old files' duplication into the new ones. The main agent writes the
gap into `AMENDMENTS.md`, traces a `REQ-A` ("this layer takes its facilities through one entry point
only"), and adds one construction task (the new module) plus one C check. The evidence for enabling that
`REQ-A` quotes `file:line`, because it names where the old files' local `sink()` / fake transport sits.

**An old rule that is already violated today takes two phases.** When a `REQ-A-C`'s current-state column
says "this is being violated right now" (27 zero-reference exports, 4 duplicated parsers), that check
cannot be all green before the change, so the task file carries two phases: phase one accepts "the hit
set equals the frozen violation list" (or "must not grow past the baseline"), and phase two accepts
"empty set". Both changes to the list — creating the list and emptying the list — belong to the main
agent, never to the task itself.

The trace matrix is also the cross-class attribution table. When a verification task reports a divergent
transition, the seam the task read names the construction task that owns that seam, and a divergence on a
`REQ-A` names the modules inside the `REQ-A`'s scope rather than some seam.

A `REQ-A` with no seam is normal, because a `REQ-A` quantifies structure. The requirement's current-state column says
which rule is violated today (or that the rule holds today and must be maintained), and the column never
lists file paths.

### 4. Split, then classify

The main agent splits per `references/task-splitting.md` and classifies each unit at the moment the unit is
cut, on the evidence of the files it owns and the thing it changes, never on its motive:

- changes production code → construction (`REQ-F`, behaviour changes) or migration (`REQ-A`, behaviour
  unchanged)
- turns a structural rule into an executable judgement → verification C
- owns only a model, harness or pin → verification
- only makes things disappear, plus rewriting the references → removal

### 5. Write the task files

Each `tasks/<id>-<slug>.md` answers three questions before any code is written, and the main agent sends
back a file that answers fewer than three:

- **what the task does** — the observable change and the boundary of the task, in one paragraph;
- **why the task exists** — the requirement sentence quoted from the PRD, the business failure that
  requirement prevents, and why these files form one seam;
- **how it is done** — the current call path with `file:line`, the design the change introduces, the reason
  that design beats the alternative the cut rejected, the ordered steps and the traps.

The header table carries task id, class, requirement, dependencies, seam or flow and the plan paths, so the
subagent can confirm at a glance that the subagent opened the right file. The owned files are listed one
per line with what changes in each, and the numbers are zero-padded so lexicographic order equals dispatch
order.

The quoted requirement sentence copies the PRD's claim, and the amendment that changes the claim updates
the quotation, because a task file that paraphrases the requirement hands the implementer a different
requirement.

The main agent applies the matching authoring file per class (`task-construction` / `task-verification` /
`task-migration` / `task-removal`), because that file states which fields the class requires, which steps
the class takes and what the class reports.

The template carries one `## Class:` block per class, and the author deletes every block except the task's
own, because a task file that keeps two class blocks tells the implementer the class is undecided.

A task file contains no tests, models, baselines or constraint scripts, because those are the verification
task's owned files.

### 6. Draw the DAG (class on the node, two kinds of gate)

The DAG is one mermaid `flowchart TD` with one node per task and the class in the node label. A
`Depends on` entry becomes an edge, and siblings in the same layer with no edge between them run in
parallel. The graph carries no cycles, no orphans and no edges without a task.

```mermaid
flowchart TD
  subgraph C["Construction"]
    T1["T1 construction · <seam>"]
    T2["T2 construction · <seam>"]
  end
  subgraph V["Verification"]
    V1["V1 verification A · model <flow>"]
    V0["V0 verification C · architecture check"]
    V2["V2 verification B · <flow> baseline"]
    V3["V3 verification B/C · rerun after the change"]
  end
  subgraph M["Migration / removal"]
    M1["M1 migration · <source → target>"]
    R1["R1 removal · <old path>"]
  end
  T1 --> G1{"model gate"}
  T2 --> G1
  G1 --> V1
  V0 --> G2{"guard gate"}
  V2 --> G2
  G2 --> M1
  M1 --> V3
  M1 --> R1
```

A gate node has no owner and no files, because the gate draws the ordering rule into the graph and a
reader cannot miss an ordering rule drawn as an edge. The main agent derives the waves as
`depth(n) = 1 + max(depth(parents))` with roots in wave 1, and recomputes the waves after every edge
change.

**The register's dependency column writes every id out**, because a range like `V02`–`V06` leaves a reader
unable to tell whether `V04` is a parent and leaves anyone checking the graph unable to tell either.
Reconciliation is a read rather than a program: the main agent takes each task's row, finds the row's node
in the DAG, compares the parents, then recomputes the waves from the edges and checks the waves against
the hand-written table. Both graphs fit on one screen, and a disagreement between the two is visible.

### 7. Dispatch

**Construction, migration and removal run on subagents**, and the main agent accepts a report only after
checking the report against the purpose, the owned files and the acceptance object. A subagent's
self-reported success is not acceptance.

**Verification dispatches by gate:**

- **model gate**: A-class verification is dispatched only after every construction task it covers has been
  accepted.
- **guard gate**: two things must be in place before the change — the B-class behavioural baseline has run
  and is frozen read-only, and, where the plan carries a `REQ-A-C`, the C-class check exists and is all
  green. Both rerun with the same command after the change: behaviour is compared bit for bit, and the C
  check must still pass. A plan whose only architectural requirement is a `J` closes this gate on the
  baseline alone, and the walk in the migration's report carries its architectural acceptance.
- **The C-class check table is owned by the verification task, not by the migration task**, because a
  migration task that needs to edit a check currently judging it is granting itself an exemption, and that
  edit needs a dated amendment ruled on by the main agent.

**Defect routing**: a verification agent that finds a production defect does not fix the defect — the
agent reports the trace and the seed, and the main agent opens a construction or migration task. The new task
re-enters the production side, and the gate closes again on the affected flows.

### 8. Audit the cut (one auditor per seam)

A cut reads plausibly and still fails on contact: a scope that is not minimal, an acceptance criterion
nobody can decide, two tasks owning one file. The cut's author cannot see that failure, because the cut
was written out of the same understanding that produced the error. The finished cut is therefore audited
by fresh readers before handoff, and the audit costs a fraction of one wrongly dispatched task.

**Grouping follows the seams, not a count.** One auditor reads one boundary: every pair of tasks that
shares a file, a flow, a gate or an observation is read by one auditor, with the tasks on both sides of
that boundary in front of the same reader. Migrations, removals and the tasks carrying a `REQ-A-J` walk
are audited whatever their group, and construction tasks that touch nothing shared are sampled — one
auditor, any of them, chosen by a reader who did not write the cut. The partition is written into the run
ledger as actual ids, so the coverage claim is a comparison. "One auditor per three tasks" reads a seam
only when the seam happens to fall inside a slice, and following the seams cannot miss one.

**The auditor is read-only and cannot rewrite the plan.** Its brief hands the auditor paths (`PRD.md`,
`TASKS.md`, the `tasks/` directory, the auditor's own slice of ids, the class authoring files) and asks
three questions per task:

- **scope** — one purpose? is the owned set minimal and sufficient, every file serving that purpose, and no
  file also owned by a sibling? does the class match the action the file describes (a move written as
  "create a module" is a construction task pretending to be a migration)?
- **acceptance** — is the criterion the one its class demands, and is the criterion decidable by a command
  the task names? construction: an observable purpose reachable from the real entry point. A: a reference
  model plus two arrays, with `k` declared and every row's expected class named. C: all green before and
  after, plus a deliberate red. migration: an oracle and a retention list. removal: an absence proof with
  zero references.
- **boundary** — are the declared dependencies sufficient and pointing the right way? is a shared file
  owned by nobody or by two people? does one seam straddle two tasks, so that neither task can be accepted
  alone?

Brief, grouping rule and the finding table are in `references/scope-audit.md`. A slice with no finding
reports "T04 T05 V01 read — 0 findings", and the slice never reports a summary of the plan or silence.

**An audit is a report.** A finding names the task id, the clause it violates, the
evidence (the quoted sentence, or `file:line` in the repo) and the smallest fix. An auditor with write
access re-cuts the plan to its own taste, and the ids every other piece of evidence is indexed by move
with the re-cut.

**The main agent reproduces every finding before acting on the finding** — opens the file, checks the
clause, confirms the claim — because subagent reports are not acceptance here either. An adopted finding
lands as a dated amendment on that task, id kept, with the DAG, register and waves refreshed; a finding
that does not reproduce is rejected with the reason recorded, never quietly dropped. Tasks changed by an
amendment are re-audited, and the rest are not. A cut with no findings is a normal outcome of this step,
and a cut with findings that all get adopted is the reason the step exists.

### 9. Review, then hand off

No document-verification script exists, and none is added, because a linter can only check presence — the
id has a field, the heading exists — while "is this sentence true and useful" admits no mechanical check.
A scored checkable half means the author optimises only that half.

The main agent walks the Verification checklist at the end of this file before handoff, then names the
plan directory and the gates the cut closed.

## Decision rules

### Class combinations (ordering)

| Must come first | Then | Reason |
| --- | --- | --- |
| construction (new flow commands) | verification A | the model describes code that already exists |
| verification B (run the baseline) | migration | no baseline, no equivalence |
| verification C (architecture check all green) | migration | no criterion, no termination condition and nothing to refuse |
| migration | verification B/C (rerun) | behaviour compared bit for bit; architecture check must still pass |
| construction (the replacement) plus its verification coverage | removal (of the old thing) | without a replacement it is not a deletion, it is unfinished work |
| migration | removal (old path) | clean up only after the move |
| removal | constraint checks (dependency graph, export surface, links) | after deleting, prove no hole was left |

The cut forbids six combinations:

- verification A and migration running in parallel on the same flow, because the model gets polluted by a
  change in flight;
- two verification tasks co-editing one model;
- one task both moving structure and changing behaviour;
- a migration with no oracle, a removal with no replacement, a rerun with no baseline;
- a migration task editing the architecture check that judges it (self-exemption);
- a construction task depending on its own verification (a cycle).

### Efficiency (how to combine for the fastest convergence)

- **Delete rather than refactor, refactor rather than rewrite.** Every extra kind of action adds an oracle
  and a rollback path.
- **Verification is counted per flow, not per task.** Three construction tasks serving one flow get one
  verification task.
- **Slice migrations and run unrelated construction in parallel**, but a flow's migration does not run in
  parallel with its verification.
- **Ship the replacement and delete the old thing together**, in the same batch, so the coexistence period
  does not become permanent.
- **With no oracle, spend one verification task buying the oracle first, then migrate**, because buying the
  oracle is usually cheaper than the migration itself.
- **A removal carries its tests in the same task**, leaving no orphan assertions (measured: about 91.4% of
  deleted tests were stale tests whose production code had already gone).

### Splitting

`references/task-splitting.md` holds the normative splitting criteria (attributability, coupling
exceptions, split signals, coherence, probing the edges, ownership summary). This file does not restate
those criteria, because a rule written in two places drifts and the reader follows whichever copy it read
last.

## Re-decomposing a plan already in flight

A plan whose principles changed, or whose implementation is stuck on a structural contradiction, is
reconciled rather than re-cut. The main agent loads this skill and its templates, pauses the writers, and
preserves three things: the current source tree, the evidence for accepted tasks, and the plan as it
stands.

The main agent checks every unfinished task against the current tree and classifies the task as accepted,
implemented but not accepted, still to do, or superseded by a named successor. A partial pass is not
acceptance of the original scope, and a partially implemented seam is not work to rebuild from zero. The
main agent writes an explicit old-task → new-task disposition table, carries every unmet requirement and
boundary across, and verifies the incoming and outgoing path sets with code so that genuinely new
prerequisites separate out from omissions. A designated replacement index or supersession pointer points
at the new plan, accepted history is never renumbered, and implementation resumes once the new DAG has
both gates drawn. Verification batches that already ran do not restart: their flows are re-pointed at the
new task ids, and only flows whose seam actually moved are remodelled.

## Pitfalls

- **Every task becomes construction.** A move written as "create a new module", a deletion written as
  "create a cleanup script", and the old thing stays forever → classify by action, not by addition.
- **A migration starts with no oracle.** Afterwards all anyone can say is "it looks the same" → dispatch
  one verification task to buy the oracle first.
- **A removal starts with no replacement.** The user loses the old thing before having the new one → build
  first, delete second.
- **One task spans two classes.** The acceptance objects conflict (behaviour vs equivalence vs
  non-existence) and failure cannot be attributed → split.
- **Two verification tasks on one flow.** Two models overwrite each other and both believe they are green →
  one model per flow.
- **A verification agent edits production files along the way.** The discovery disappears into an
  unreviewed diff and the class boundary goes with it → report the trace, let the main agent open the task.
- **An architectural requirement accepted as "behaviour unchanged".** That is only a guard, not an
  acceptance criterion; without a C check the migration has no termination condition and nothing to refuse.
- **A migration loosens the constraint along the way.** Once the check is loosened the migration is
  "compliant" by construction → editing a rule that judges you requires an amendment first.
- **A performance requirement with no baseline.** No before means no after to attribute; only "some
  optimisation was done" remains.
- **Numeric quotas treated as the criterion.** Splitting to hit a file count or a step count leaves two
  halves sharing one seam → size is a judgement; if you cannot name the coupling, do not split.
- **The plan claims a surface nobody builds.** The PRD lists a screen and the task set never touches it →
  before dispatch, sweep the PRD's surface list against every construction purpose.
- **Several new spec files, zero shared fixtures.** Six verification tasks each declare their own `sink()` /
  fake transport, and six different understandings of "what a request recorded" → trace a `REQ-A` and add a
  construction task (the test-bench module) so all six take their samples through it. Existing convergence
  gates cannot catch this: their marker lists are finite enumerations, and a newly invented set of names is
  not on them.
- **A `REQ-A-C` check written as "all green before the change" for a rule that is already violated today.**
  The guard gate can never close from day one, so either someone relaxes the check or the whole batch
  stalls → make it two phases (freeze the violation list → empty set) and give the list's upkeep to
  the main agent.
- **Artifacts landing where a gate enumerates them.** A new check script and a frozen baseline
  (transcript, duration, violation list) dropped into a directory that has an existing count or list
  pinning it means touching a contract that is not yours → before landing, run
  `grep -rn 'readdir' <the scanning side>` to find which directories are enumerated and which are not; a
  directory nobody enumerates is where the new artifact belongs.
- **The cut audited by its author.** The person who wrote the split reads it back as confirmation, finds
  the wording satisfying and the seams intended → a fresh auditor per seam boundary, reading the PRD first
  and the task file second, with the acceptance criterion of the class in hand.
- **An auditor handed write access.** It re-cuts the plan to its own taste, every id the register, the DAG
  and the trace matrix are indexed by moves, and the audit's findings and the rewrite become
  indistinguishable → the auditor reports; the main agent amends.
- **Findings adopted without reproduction.** "The acceptance criterion looks vague" arrives ten times a run,
  half of them wrong, and each one silently widens a task → reproduce it, or reject it in writing with the
  reason.
- **`floor(n/3)` auditors for `n` tasks.** The remainder is a task nobody audited, and the report says the
  audit is complete → `ceil`, and check the number of covered ids against the register before acting.

## Verification

**The index carries the cut:**

- [ ] `TASKS.md` holds exactly one mermaid DAG, with class labels and both gates; the register has one line
      per task recording its class; every node has a task file.
- [ ] Task bodies are not duplicated between `TASKS.md` and `tasks/`.
- [ ] The register's dependency column equals the DAG's edges, and the waves are derived from depth and
      cover every task.
- [ ] The DAG has no cycles, no orphans and no ownerless gates, both clusters are drawn, and every
      verification and migration node hangs under its gate.
- [ ] `REQ` traceability is complete in both directions, and each row's seam names the construction task
      that owns it.
- [ ] Every surface the plan claims to deliver is produced by some construction task's purpose or owned
      files.

**The tasks are executable and acceptable:**

- [ ] Every task has a single purpose, and its class matches its file contents (construction has no checks,
      verification has no production files, migration has an oracle, removal has an absence proof).
- [ ] Every task's owned set is the minimal sufficient set for that work, and every file has exactly one
      writer.
- [ ] No task file carries tests, models, baselines or constraint scripts.
- [ ] Every migration names its oracle and its retention list; every removal names its replacement and the
      evidence that references reached zero, and a removal's tests die with the removal.
- [ ] Every flow has exactly one model file and one harness entry.
- [ ] Every `REQ-A-C` has a C-class verification task holding its check, that check was all green before the
      migration, and every `REQ-A-J` names the walk that accepts it with the walk in the report.
- [ ] No task changes both a structure and the check that judges the structure.
- [ ] Reading one task file alone is enough to start work, because the file states what the task does, the
      requirement it serves and the approach against the current code.
- [ ] Every task file states what would make its acceptance fail, not only what the command produces, and a
      criterion satisfied by an artefact existing is sent back.
- [ ] Every task's design is settled against the current code: the file names where the code goes, the
      helper it reuses and the alternative the design beat, and no task defers a design choice to the
      implementer.
- [ ] Every comparison-based criterion names one perturbation that must make it red — B's baseline
      comparison as much as C's injected violation.
- [ ] Every multi-step task declares its checkpoints, and no task describes a "rollback point" instead of a
      step to resume from.
- [ ] No numeric quota was used as a splitting criterion, and any unit beyond "needs two seams to describe"
      has been split or has its coupling written down.

**The audit closed every finding:**

- [ ] Every task was read by an auditor that did not write it, every seam boundary was read from both sides
      by one reader, the sampled construction tasks are named, and each finding is either adopted by a dated
      amendment or rejected with its reason recorded.

> Cross-skill references name the sibling skill and the file separately:
> `skill("pdd-decompose")`, then read `references/task-construction.md`. Every sibling is registered under
> this plugin's namespace, so the skill argument always carries the `pdd-` prefix and the path is
> relative to that skill's own directory.

## References

- `assets/TASKS.md` — index template: two-gate DAG with classes, register, trace, dispatch.
- `assets/TASK.md` — task template: field shapes and report format for the four classes.
- `references/task-construction.md` — construction: a new observable behaviour.
- `references/task-verification.md` — verification: modelling (A) and guarding (B).
- `references/task-migration.md` — migration: moving production code, tests, docs.
- `references/task-removal.md` — removal: delivering a non-existence.
- `references/scope-audit.md` — the pre-handoff audit: grouping arithmetic, the read-only brief, the three
  questions per task, the finding table, and what the main agent does with a finding.
- `references/task-splitting.md` — normative splitting criteria: attributability, coupling exceptions,
  signals, coherence, probing the edges, ownership.
- `references/testing-methodology.md` — the testing regime: one decision table per operation,
   covered to `k` by a positive array and a constrained covering array where the table is dense or this
   plan changes a rule, with class partitions and gates. The only place testing is specified.
- `references/atomic-task.md` — worked examples of splitting, shapes that must not be split, fragmentation
   counters.
- `references/ownership-rules.md` — one writer per file, with the four classes' boundaries and the
   test-deletion rule.
- `references/pitfalls.md` — the full catalogue; the testing-related entries there are historical.
