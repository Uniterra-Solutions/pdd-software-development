# Dispatch pitfalls

Every entry in this file is a failure mode that actually occurred during dispatch and acceptance,
with the mechanism and the fix; `SKILL.md` indexes the entries by the same groups. Read the entry
before dispatching a layer, and again when a gate goes red.

## 1. Dispatch discipline

- **Treating a subagent's self-report as evidence.** "Done" does not mean the purpose is observable
  from the real entry point, nor that the delta stayed inside owned, so acceptance is always done by
  the dispatcher, which reads the raw output rather than the report's conclusion.
- **Dispatching off the DAG.** The hunch that a task "looks like it can start now" voids every later
  attribution once one task jumps ahead, and the ready set is computed only from accepted
  dependencies.
- **One subagent carrying several tasks.** Two tasks in one brief mean a failure cannot be
  attributed to either seam, and the intersection of the two owned sets belongs to nobody.
- **Parallel subagents running `git`.** Concurrent `git add` / `checkout` / `stash` trample the
  user's work; only the dispatcher touches git.
- **Breaking the partial order while splitting into waves.** When the parallelism ceiling is below
  the ready set, the edges still hold between waves, so pulling a second-wave task into the first
  wave is a reordering, not a schedule.
- **Opening the next batch before closing the last one.** Worktrees from the previous batch, still
  holding the older baseline, are read as current, so the second batch's green is measured against a
  tree that is missing the first batch's merged deltas.

## 2. False green

- **Exit 0 while running zero cases.** A wrong selector, a directory outside the include glob, a
  missing mount — the command succeeds and nothing executes, so green without executed volume is
  pending.
- **Tests derived from the implementation.** Writing assertions while looking at the code you just
  wrote measures that implementation, not the requirement, and A-class tests are written from the
  decision table and the report.
- **Editing the test afterwards to make it pass.** The only legitimate fix is the production code,
  so stop when the contract does not fit.
- **Blaming the environment without rerunning.** Font version and toolchain differences can be the
  real cause or an excuse, and the dispatcher runs the same command once to tell the two apart.
- **Rerunning until green.** Rerunning is not fixing: one isolated rerun is allowed to exclude a
  flake, the result is recorded as a waiver, and no further gate budget is spent on the rerun.
- **A green check that never bit.** A check that always passes proves nothing, so C-class injects
  one violation by hand and must go red, and B-class confirms its baseline bites the same way.

## 3. Gates and ordering

- **Dispatching downstream with the gate unmet.** "Do it first, add the check later" cancels the
  gate: an A-class model describes code that is not settled, and a B-class baseline compares new
  code with itself.
- **Modelling before the construction lands.** The model describes an imagined implementation, the
  properties pin down a design fantasy, and the first real behavioural change is reported as a model
  defect.
- **A migration task editing the check that judges the task.** Once the check is loosened the
  migration is compliant by construction, so any change to a constraint, a baseline or a pin
  requires a dated amendment first.
- **Reading a gate condition as advice.** The gate means "unmet, so do not dispatch"; reading "meet
  the gate if possible" into the condition makes the whole ordering meaningless.

## 4. Shared state

- **Two writers on one file.** Whoever integrates second silently swallows the earlier delta, and
  both report success.
- **A shared registry / barrel / route table with no owner.** The router table, the plugin list, the
  app factory's `register`, the static mounts — no single subagent can own these surfaces, so the
  dispatcher builds them before dispatch and declares them read-only.
- **A shared build target.** Two subagents sharing `target/` (or its equivalent): one's clean
  deletes the other's artefacts while both commands still exit 0.
- **A subagent reaching across worktrees.** Creating or removing a worktree, merging,
  cherry-picking, cleaning shared artefacts — all of that work belongs to the dispatcher.
- **An interrupted subagent leaves a stable mutation.** An unrestored mutation can be stable and is
  then copied into every worktree and into the main baseline, so recover from evidence (last known
  good checkpoint, the mutation script and its backups), keep the mutation as evidence, and restore
  only that one hunk.
- **The batch ends with the merge deferred.** The next batch opens on a baseline that predates the
  previous batch's deltas, and when the merge finally happens the conflict is real and
  unattributable, so merge at the end of the batch, not at the end of the run.
- **Merging into whatever `HEAD` is now.** The user switched branches mid-run and the merge succeeds
  onto the wrong one, so the merge target is the branch recorded before the first worktree existed.
- **'Removed' means the directory only.** The `pdd/<task-id>` branch survives, the next run treats
  the branch as current work, and `git worktree list` still shows a prunable entry, so removal is
  the four commands, ending with reading `git worktree list`.

## 5. Class overreach

- **A construction task writing tests along the way.** Writing tests along the way is the old
  model's new-file tax: every task adds one more assertion file and the suite only grows, whereas
  construction delivers behaviour.
- **A verification task editing production code.** The defect disappears into an unreviewed diff and
  the report loses its credibility, so verification reports the trace, the seed and the minimal
  sequence.
- **A migration changing behaviour along the way.** The difference is unattributable and there is no
  rollback point, so behaviour changes go into their own construction task, after the migration is
  green.
- **A removal leaving comment corpses.** `_old` suffixes, `if false`, permanent coexistence: dead
  code stays and no task is responsible for the dead code any more.
- **Production code deleted, its tests kept.** The suite starts testing something that no longer
  exists and stays green because the assertions run against a mock, so the tests that die with the
  production code belong to the removal task.
- **A removal with no replacement.** The user loses the old thing before having the new one, so the
  replacement ships and is covered by verification first.

## 6. Attribution

- **Red pointing at a file outside the diff.** Assume contention first: one isolated rerun, and a
  still red run is a real regression.
- **Waiting on the agent instead of on the observation.** Under load the assertion runs before the
  state commits, so "green alone, red in the suite" looks like a flake but is a race; wait on the
  artefact being observed, not on a longer timeout.
- **`instanceof` across a dynamic loader.** The same code is two constructors in two loaders, so use
  structure or a marker, not identity.
- **A forward reference inside a build artefact.** The artefact refers to something that does not
  exist yet and only a cold start exposes the dangling reference, so verify with a cold start, not
  with incremental output.

## 7. Contract and reality

- **Rewriting a clause because "this is how it really is".** The rewrite turns the contract into a
  documentary, so when reality conflicts with the contract, stop and report; `pdd-decompose` changes
  the contract and the user decides whether to re-dispatch.
- **Cramming two behaviours into one task.** To avoid stopping, two things are done in one task, and
  the price is a failure nobody can attribute.
- **Treating "unsatisfiable" as something to route around.** A subagent reporting unsatisfiability
  is doing its job, and routing around the report (narrowing the domain, renaming, adding an
  exception) silently gives up that requirement.
- **Stopping without recording.** The value of a stop is the three things the stop leaves — the
  command and its raw output, the minimal counterexample, and the contract clause the stop
  contradicts — so missing one sends the next person back to scratch.

## 8. Workflow B (no `TASKS.md`)

- **An estimate of effort used as the entry test.** The hunch "it looks simple" is not one of §B1's
  five clauses, and the clauses are read off the PRD, so a wrong entry ends as a flow nobody
  modelled, merged green.
- **Writing a small `TASKS.md` so the run can continue like A.** The cut becomes a contract while
  carrying no gates, no classes and no audit, and the next run trusts the cut to mean what
  `TASKS.md` means, so B's cut lives in the run ledger and dies with the run.
- **Cutting by file count to get parallelism.** Files that must change together are one seam, so
  splitting the seam fails both slices' observation and neither slice can merge.
- **Accepting on "its tests pass".** B has no class table and therefore no weaker standard to fall
  back on: the requirement is observed from the real entry point, or the slice is retained.
- **Adding one more slice after a discovery.** The fourth disjoint group is the signal that the plan
  needed decomposing: close the worktrees and promote, rather than re-cutting quietly so the run
  keeps its label.
- **A commit subject that names the surface but not the requirement.** B leaves no task files, so
  the `REQ-F` id is the only trace from the code back to the plan.
