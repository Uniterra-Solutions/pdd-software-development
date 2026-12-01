# Worked examples and boundaries of task splitting

`references/task-splitting.md` gives the criteria, and this reference gives the worked examples,
the counterexamples and the conditions for relaxing the criteria. The skeleton of the criteria
is one observable purpose, one identifiable entry point or one flow, one set of files owned
alone, and one subagent finishing the whole task in one go. **No numeric ceiling** applies,
because size is a judgement rather than a quota, so the reader judges size and does not count
tasks.

## 1. The three questions

1. **Which entry point?** One `file:function`, one route, one CLI command, one migration file. A
   reader who can list several entry points is probably looking at several tasks.
2. **Which result?** One change a caller or reader can observe.
3. **When the task breaks, can the failure name the task?** If the failure makes the reader suspect
   the task next door, the cut is in the wrong place.

The header of the task file must answer the three questions above (`Seam` / `Purpose` /
`Files owned`), so a header that cannot answer the three questions means the split is not
finished.

## 2. Four worked examples

### 2.1 Construction: "admin routes need an API key"

Done as one task, the work gets three things wrong: five routes, two behaviours, one shared
guard. The split below separates the three:

- `T1` the guard itself — `auth/require-key.ts:requireKey`, not wired into any route yet. The
  guard owns the refusal classes and the refusal body, and the repo holds exactly one copy of
  the guard.
- `T2`..`T4` one per route family — each route family imports the guard, and each route family
  makes the route family's surface reachable from the real router.
- `T5` registry registration — makes `T2`..`T4` actually get walked, observed through the real
  entry point (a request in `server.ts`), without hand-assembling the app.

The shape of the refusal body lives only in `T1`. Five tasks restating one predicate are five
copies that each drift on their own, so the route tasks never restate the refusal body.

### 2.2 Construction: "settings page redesign"

One stylesheet has one owner, so the cut never follows a CSS file. The cut follows "where a
wrong implementation would break", because a failure becomes attributable to a single task only
at that boundary:

- `T1` the token sheet — every later task imports the token sheet; the values are transcribed
  from the table in the PRD.
- `T2` the form components on the page.
- `T3` page layout and spacing.

### 2.3 Migration: "move the settlement calculation into core"

- Settle the oracle before moving anything: an existing suite covers this calculation, or a
  verification task is dispatched first to build the model.
- `M1` move the interface first (call sites point at the new module, the inside is still the old
  implementation), green.
- `M2` move the implementation next (the new module takes over the calculation), green, running
  the same oracle for a bit-for-bit comparison.
- `R1` finish: the old module and the old module's tests disappear together
  (`references/task-removal.md`).

The split gives three rollback points, with only one thing changing at a time, because merging
`M1` and `M2` into one task leaves a failure indistinguishable between interface and algorithm.

### 2.4 Removal: "remove the old helper"

- Prerequisite: the new helper is already in place and covered by a flow model.
- Run the evidence that references are at zero first: `git grep -n "legacyHelper"`, and paste
  the result into the task.
- `R1` rewrite the referencing sites → delete the body and the body's tests → run the absence
  proof (grep returns zero, compilation passes, link check passes).

A removal task that deletes production code but leaves the tests in place leaves the suite
testing something that does not exist, and the suite may still be green, because the tests
assert against a mock.

## 3. Shapes that must not be cut

- **One rule cut in two.** The rule "never write back the old stamp after writing the new one"
  is the same rule across two observations, and cutting the rule apart gives two halves that are
  each true on their own while the pair is never looked at.
- **A task that exists only to compile.** The files belong to the task that needs the files, so
  no separate compile task is cut.
- **Two files that must change together.** A schema and the types generated from the schema, or
  a component and the stylesheet only the component uses, make one seam with two owned files and
  one task.
- **A task that "writes checks for the previous one".** A check-writing task moves the
  description away from the flow the description describes, so the plan ends with one model per
  seam instead of one model per flow.
- **Cutting mechanically by symbol, by file, by layer.** Mechanical cutting by symbol, by file
  or by layer is diff partitioning rather than decomposition, because none of the pieces can
  break on its own and name a behaviour.

## 4. Counters for fragmentation

When the node count grows but the width does not, the cut fragmented, so the cutter checks every
counter below:

- **Siblings, not a chain.** Two tasks cut out of one coarse task have no edge between the two
  sibling tasks, and an edge the cutter needs means asking whether the second task is the same
  behaviour read from a later point.
- **A shared prerequisite needs its own unit.** A fixture, a guard, a registry or a migration
  baseline gets one task, the rest depend on that task, and the rule is written once.
- **Separating a verification unit from a construction unit is legitimate.** When a flow covers
  so much behaviour that one model struggles, another verification task owns an adjacent flow,
  because that task adds no production writer and each flow still has only one model file.
- **Only if the width grew was the cut right.** The cutter recomputes the waves after cutting,
  because an unchanged second-wave member count means the split bought only a handover and the
  original coarse task was right.

## 5. When to relax, and when not to

**An objective constraint is three things holding at once:**

1. **Identifiable.** The constraint is one the reader can point at rather than feel: the
   generated client and the schema are checked in together; the repo's layering threshold
   rejects the import a smaller cut needs; the compiler pulls the constraint into a single
   translation unit.
2. **Not further divisible.** The reason the smaller shape fails is the product or the
   toolchain, not the plan's convenience. If a re-cut exists that preserves the same
   attributability, the re-cut wins.
3. **Still attributable.** After relaxing, a failure is still absorbed by one behaviour. If the
   larger unit delivers two results that can ship separately, the larger unit is not one task.

**Legitimate examples** (put in the task file's coupling exception field, stating which
constraint, which files and which oracle covers the whole in one pass): a generated client and
the generated client's schema must land at the same time; a migration must backfill before the
migration creates the index, in the same file and the same order.

**Illegitimate reasons**: "splitting into two adds two tasks" — task count is not the cost
model, handovers are; "it's one commit anyway" — a commit is not a unit of work;
"the model is hard to place" — that reason means the flow's boundary is wrong, not that the
criteria are wrong; "the diff is already written" — written code is not a constraint on the
split; "everything touches the router" — then the router is a shared prerequisite, and the
behaviour tasks depend on the router.

## 6. Per-task check before dispatch

- [ ] the header names one task's seam or flow;
- [ ] the class is one of the four, and no task owns both production files and model files;
- [ ] the owned set is the minimal sufficient set for the task; larger ownership is traded for
      identifiable coupling;
- [ ] the steps are ordered, each step changes one thing and can be rolled back independently;
- [ ] a multi-step task declares its checkpoints — which steps commit separately, and the step a
      failed run resumes from — so a failure costs the failing step, not the whole task;
- [ ] every owned path is named after the function the path performs and contains no task id
      (`tests/t3_router.spec.ts`, `T03-x`, `guard_t3`, `test_t3`, `task_3` are all disallowed);
- [ ] when a task breaks, the failure does not make the reader suspect the task's siblings.
