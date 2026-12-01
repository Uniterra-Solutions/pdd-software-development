# Migration tasks (migration)

**Definition**: move production code, tests or documentation from one structure to another
structure, with observable behaviour unchanged.

## When to use

- Adjustments to module boundaries, directories, internal APIs, data flow, internal schema shape.
- Relocating and regrouping tests (not deleting the tests).
- Documentation reorganisation: moving sections, merging, rewriting into a new structure.

## Prerequisites (all required)

1. **Oracle present** — the existing suite is sufficient to decide, or a previous verification task
   has already established a model / baseline; a migration with neither is blind editing and must
   not be dispatched. Where no oracle exists, spend one verification task first to buy an oracle,
   because buying the oracle is usually cheaper than the migration itself.
2. **Acceptance object named** — if the migration serves a `REQ-A-C`, the executable check for that
   rule must already exist and be all green, and the check is the task's acceptance; the behavioural
   oracle is only a guard. If the migration serves a `REQ-A-J`, the acceptance is a walk recorded in
   this task's own report: which files were read, against which clause, and the arrangement that
   would have made the rule false. No task is opened to write that walk.
3. **Retention list** — the flows, behaviours and structural constraints this relocation must retain
   (dependency direction, export surface, execution-time budget), listed one by one: writing
   "behaviour unchanged" amounts to writing nothing.
4. **Slices and checkpoints** — each step should be independently green, and a step that is not
   green stops the run rather than carrying more work on top of the red step. The steps that are
   green are committed as they pass, so a failed run resumes after the green steps instead of from
   the baseline; slices whose owned files are disjoint may be dispatched in the same layer.

## What to write in the file

The file answers three questions before the fields below: what the task does (its observable change and
its boundary), why the task exists (the requirement quoted from the PRD, the failure the requirement
prevents, and why these files are one seam), and how the code changes (the current call path with
`file:line`, and the design the change introduces). The fields below are the class-specific detail that
completes those three answers.

1. **Source** — where the material is moved from (files, symbols, sections), expressed as a set.
2. **Target** — where the material is moved to. The target structure is itself the deliverable, so
   write the target structure clearly; migration is the only task type in this project that is
   permitted to describe structure.
3. **Preserved** — the retention list (flow id, constraint name, API surface).
4. **Files owned** — both the source side and the target side belong to this task; one writer at a
   time.
5. **Steps** — each step is one structural action; the last step removes the old path (leaving no
   long-term coexistence, unless there is an explicit deprecation window and expiry condition).
6. **Checkpoints** — which step's state is committed on its own, and the step a re-dispatched run
   starts from. A checkpoint is not "where the rollback points are": a rollback point invites
   returning the whole worktree to the baseline, and that return discards the steps that passed.

## Writing rules

- Relocation and behaviour change must not be in the same task. To change behaviour at the same
  time, get the refactoring green first, then open a construction task.
- Move one layer at a time: interface first, then implementation, then data.
- Removal of the old path belongs to this task or to one removal task immediately after the
  migration; do not let "temporary coexistence" become a permanent state.
- Tests follow production code when the code moves, but assertions must not be loosened; loosening
  is a behaviour change.
- After documentation relocation, internal links and cross-references must still resolve, a
  constraint that can be checked before dispatch.

## Performance-oriented migration

Performance improvement almost always belongs to architecture requirements: only a structural change
brings an order-of-magnitude gain. Such tasks must therefore state three things — the measurement
method (instrument and command), the current baseline, and the target budget — and report the
measured value after the change. An "optimisation" without a baseline can be neither accepted nor
rejected, so the three statements are a dispatch prerequisite.

## Report on completion

- For a `REQ-A-C`: the pass/fail of the check after the change. For a `REQ-A-J`: the walk — files
  read, clause, and what would have made the rule false.
- Evidence for each item of the retention list: which oracle shows the item unchanged.
- Performance cases: baseline, budget, measured value, same instrument and same command.
- Structural contrast: source set → target set.
- Whether the old path has been removed.
- Coexisting artifacts deliberately left behind and their expiry conditions.

## Failure shapes

- **Starting work without an oracle** → after the change you can only say "it looks the same".
- **Moving files and changing behaviour in the same task** → the difference cannot be attributed,
  and no checkpoint tells the next run where to resume.
- **The old path is kept forever** → two structures coexist long term, which is more expensive than
  not changing at all.
