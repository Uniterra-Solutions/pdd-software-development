# Ownership rules for a task plan

Every rule below exists to keep **one writer per file**, because a second writer on one file means two
tasks editing the same bytes in parallel worktrees, where the later integration loses the earlier delta
silently and both children report success.

## Hot files and shared artefacts

- **Each hot file gets one owner.** When two tasks need the same hot file, the earlier task owns the file
  and the later task depends on the earlier task.
- **The main agent assigns shared hot files to the root task.** The manifest, the lockfile, the shared enum
  or type module, the migration chain and the harness entry point belong to the root task, and later tasks
  import them. A dependency discovered missing is an escalation, because a local edit reopens the
  collision the assignment prevents.
- **The root task declares every command entry point the plan invokes** — a script alias for the
  migration, the backup, the CLI, the SPA build and each runner — even where the file behind the alias does
  not exist yet. A manifest missing one alias forces the integrator to reopen the manifest mid-plan.
- **A migration family split from the rest of the schema gets its own file.** When one table family
  belongs to a different task than the rest of the schema (audit, event/outbox), each family gets its own
  migration file and its own writer.
- **A shared guard or predicate gets its own task.** Two or more endpoint tasks that need the same guard
  depend on that task, so the rule is implemented once and each endpoint only has to make its surface
  reachable.

## Class boundaries

- **Construction and migration own production paths.** Neither lists a flow model, a harness entry point
  or a pin file.
- **Verification owns model paths only.** Verification may not list a production file, and verification
  does not fix what verification falsifies: the finding goes to the main agent as a construction or
  migration task.
- **Migration owns both sides of the move** — source set and target set — because a single writer holds the
  old and the new at the same time. Migration may not also change behaviour, because that change is a
  separate construction task.
- **Removal owns the deletions and every file that referenced the deletions**, including the tests,
  fixtures and documentation sections that die with the thing. The task that deletes a subject deletes the
  subject's tests, and no later verification pass rediscovers them.
- **Architecture checks belong to a verification task, never to the task the check judges.** A migration
  that edits the constraint deciding whether the migration passed has exempted itself, and the edit needs a
  dated amendment and the main agent's ruling. The same rule covers a baseline, a pin and a frozen
  expectation.
- **One flow, one model file, one verification task.** Two tasks editing one model commit the same
  collision as two tasks editing one source file, with a slower failure mode: the second run overwrites
  the first task's properties.
- **An oracle is read-only while the migration or removal it guards is in flight.** A task that wants to
  change a pin, a baseline or a frozen expectation raises a dated amendment first, because editing the
  oracle mid-flight destroys the equivalence proof and leaves a set of new tests that merely agree with
  themselves.
- **Existing test files are production surface.** When a behaviour change falsifies an existing assertion,
  the task that changes the behaviour updates or deletes the assertion in the same task and names each
  path in the report. New model apparatus is never written in that task.

## The object that carries a helper needs an owner

A plan calls a helper `h.x`, so the object that carries `x` needs an owner: where the flow model reads a
property of a shared fixture (`h.inspect`, `h.ledger`, `ctx.db`), the file that constructs that object
appears in some unit's *Files owned*, usually the support module nobody listed. Two alternatives exist:
the author gives that file to the unit which adds the property, or the author expresses the helper as a
free function over the seam the caller already holds (`inspect(h.db)`).

## Declaration sites, barrels and registries

- **Name the declaration site rather than the barrel.** A module that only `export * from './enums.ts'`
  accepts an "add two error codes" edit and changes nothing at runtime, so the author greps the symbol
  first (`git grep -n "export const ERROR_CODES\|export type ErrorCode" -- src`), names the declaring file,
  and lists a barrel only where the task changes the barrel.
- **The author checks the repo's own gates before naming an import path.** A meta-check that permits only
  the barrel entry (`from '../support/index.ts'`) makes every direct module import red at the layer gate,
  and that gate is behaviour the plan may not change, so the step gives way to the gate. The author greps
  the harness for such a scan before the steps say "import from `path/to/module.ts`", gives the barrel to
  the root task, and lets each module task register itself in the commit that creates it. Route tables,
  plugin lists and `register()` calls follow the same rule: an enforced single file is a registry with one
  owner.
- **Where a registry, a policy table and a count-pinning check are all shared**, every endpoint task edits
  the same three files, so the one-writer rule collapses a per-endpoint split into **one task per route
  family**.
- **Every exported hook needs a caller with an owner.** A registrar, plugin, route table, component or CLI
  takes effect only when another file invokes the hook, so the hook becomes a deliverable once the
  invoking line has an owner. Where the invoking file belongs to the root task or to another unit, nothing
  names that line, so the author gives the call site an owner — as a wiring step in the task that owns the
  caller or as an explicit integration task — and observes the effect through the real entry point
  (`server.ts`, the app's route table) rather than a fixture that constructs the registrar by hand.

## Oracles that pin the set a task grows

- **The author greps the harness for every oracle that pins the set this task grows.** A hard-coded route,
  table or migration count sits in more than one place — the same total appears in a contract check and in
  a support helper — and an exhaustive `{ readonly [T in InspectTable]: … }` map turns one new table into
  TS2741 in a file no task owns. The author runs `git grep -n "<the literal>" -- tests` and
  `git grep -n "\[T in " -- tests` before dispatch, then gives every hit an owner or records that the
  main agent repairs it.
- **A baseline about baselines carries the same hazard with no literal to grep.** A group baseline that
  pins another spec's assertion count, its collected-case count, its titles and a suite-wide total goes red
  as soon as any change adds an assertion, so the author searches for `GROUP_BASELINE`, `assertions:` and
  `collected:`, and assigns both the entry and the totals to the unit whose additions move them.
- **A behaviour change that makes a pinned total wrong owns the pinned total.** Correcting the number is
  part of the change rather than a follow-up, because leaving the number red hands the next agent a false
  failure.

## Harness collection

- **A new package stays inside the main runner's include globs.** A project including `tests/**` collects
  no spec under a new top-level package: the run exits 0 with zero files and the reachability claim is
  void. The author keeps the specs in the main tree and the source plus packaging in the new package, or
  adds a project that includes the new package, and the verification unit's harness entry point states
  which.

## Task size and integration

- **A task stays within one subagent session.** A task that needs a long chase through unrelated modules
  gets reconnaissance first, then a smaller task.
- **The author treats reconnaissance unit lists as candidates.** The author checks the owned paths, the
  caller and the domain before assigning ids, and accepts a larger coupled unit only after checking the
  unit's concrete reason and owned paths. Forcing them, or excluding a necessary third file to meet a size
  target, costs the attribution instead.
- **Integration gets its own operation.** Registrations, generated artifacts and compile-coupled
  retirement catalogues get an exact integrator-owned operation with its prerequisite set and file list. A
  behavioural cutover stays behavioural, because renaming the cutover mechanical evades the limits and a
  structural task invented for a deletion has no observable outcome. Every retained behaviour needs its
  own executable successor, and a pure mechanism retirement needs an explicit inspected disposition.
