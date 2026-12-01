# Task splitting — normative criteria

This file is the whole of what `pdd:decompose` says about "how to cut". `SKILL.md` reads the PRD, assigns
classes and orders the sequence, and this file decides where to cut and why a cut is allowed.

Task splitting serves one thing: **a failure must be attributable to a single unit.** Parallelism is a
by-product of that, and thirty tasks that cannot say which one broke are worse than eight that can.

**No numeric ceiling applies here.** A file count, a step count and a line count are not criteria, because
each count can be padded and a padded split costs more than a coarse one. The criteria below are
descriptive rather than numeric.

## 1. The shape of a unit

A task has four parts: one observable purpose, one identifiable entry point or one flow, one set of files
the task owns alone, and one subagent that finishes the task in one go.

Three questions decide whether a candidate satisfies that shape:

1. **Which entry point does it change?** Two entry points mean two seams and two tasks, or one task with an
   explicit coupling reason.
2. **Which result does it deliver?** Two results that can ship independently are two tasks.
3. **When the task breaks, can the failure name the task?** A task whose failure makes the reader suspect
   the task next door sits on the wrong cut.

## 2. Why a unit may exceed "looks small"

Coupling is identifiable rather than felt, and each of the following is enough for a unit to keep every
file the unit needs:

- artifacts generated together with the code (client, types, schema) must land at the same time as their
  source;
- the repo's layering threshold forbids the import path a smaller cut would need;
- a seam's success and its refusal cannot be observed separately;
- the harness collects fixtures only from that file, or the registry recognises only that one registration
  point.

**Convenience is not a reason.** "Two more tasks", "the diff is already written" and "one commit is
tidier" change nothing in the criteria.

For a unit that exceeds "it takes two seams to say it", the task file's coupling exception field records
three things: which constraint, which files, and what compensates (which oracle covers the whole in one
pass). An exception must be something the next reader can take up and refute.

## 3. Signals that it should be cut

Each signal below is a reason to "go and look once", and the author decides after measuring the actual
repo:

- the purpose shows two results that can ship separately ("X and Y", "X first, then Y");
- the owned files span layers that do not import each other (migration + route, schema + component);
- some step says "also", "likewise" or "repeat the above", which is talking about a second instance;
- a task's result can be read only through a surface owned by another task;
- a task's owned set has grown too large to be read within one session of one subagent;
- its steps fall into groups whose owned files are disjoint and each group is green on its own, so the
  author cuts one same-layer task per group. A commit is not a workspace, and "it lands as one commit" is
  not a reason to keep the groups in one unit.

## 4. Shapes that should not be cut

Five shapes look atomic and in fact strip the plan of attributability:

- **One behaviour cut in half.** The two halves land separately and the pair is never looked at, and this
  cut is the most tempting, hence said twice.
- **A task that exists only so another one compiles.** That is a dependency, and the files belong to the
  earlier task.
- **Cutting by file.** Two files that must change together to keep one behaviour are one seam.
- **A string of small tasks.** Units with no real ordering are siblings, and ten small tasks buy handovers
  rather than parallelism; after cutting, the author recomputes the waves and sees whether the width grew.
- **Scattering a shared prerequisite among its consumers.** A guard, fixture, registry registration or
  generator that two tasks both need gets its own unit, declared once.

## 5. Every edge must be probed against a live seam

The author probes every dependency A → B by asking whether the result A declares can be reached with only
A landed and the downstream absent.

If A's result needs a production change owned by B, A cannot come before B, so the author moves the
behaviour into B, turns A into an explicit fixture or contract prerequisite, or inverts the dependency. A
counterexample that can be fixed only by editing a production file nobody owns is a contradiction in the
split, not an implementation failure.

## 6. Assigning classes (done at the same time as the cut)

Requirements divide into two classes first, and the task class is derived from that division (`pdd:plan`
v2.1):

| Requirement | Acceptance object | Corresponding task |
| --- | --- | --- |
| `REQ-F` functional requirement | falsifiable once the behaviour is modelled | construction + verification A |
| `REQ-A` architectural requirement | the code obeys the declared architecture | migration / removal + verification C |

| Task class | Criterion | Files owned |
| --- | --- | --- |
| construction | a new observable behaviour appears (serves `REQ-F` only) | production code, schema, migration, config |
| verification | turns something already present into something decidable | A: model, harness, pin; B: baseline; C: constraint script |
| migration | structure changes, behaviour does not | production files on the source and target sides, tests, docs |
| removal | something disappears | the deleted files, plus every file whose references are rewritten, plus the tests that die with it |

When one requirement needs both new behaviour and new structure, the PRD carries two requirements
(`REQ-F` plus `REQ-A`). If the author discovers the need only at the splitting stage, the author goes back
to `pdd:plan` and adds one, and the author never mixes the two classes at the task level.

Three rules follow from that division:

1. **Editing production code is construction or migration, even when the motive is a defect found by
   verification, and even when the edit is one line.** There is no mixed class.
2. **One verification task, one flow.** Two flows are two tasks, because the failure report and the model
   file are both per flow.
3. **A prerequisite shared by two verification tasks** (harness entry, generator, fixture loader) is itself
   a verification task and lands first, otherwise both sides edit it.

## 7. Ownership

One file, one writer is the invariant all the rules above serve. The manifest, the lockfile, the shared
enum or type module, the migration chain and the harness entry go to the root task, each hot file gets one
owner, shared guards, fixtures and objects carrying helpers each get one owner, and every exported hook
needs an owner that owns the call site. The complete list (declaration points, barrels, registries, the
oracle that pins the set, harness collection) is in `references/ownership-rules.md`.

## 8. How a unit is written down

A unit is written down as its scope, the requirement it serves, the approach against the current code,
the owned set and the ordered steps, and that is the whole contract (`assets/TASK.md` is the table). Two things the author decides at splitting time and the
writer must not lose:

- **a seam is a production entry point** (`file:function`, route, command), because the trace matrix maps
  `REQ`s onto the seam and the failure report names the seam too;
- **a unit can start from its own files alone**: the author states the seam, every boundary and the
  approach against the current code, and leaves naming and mechanical detail to the subagent.

## 9. Per-task check before dispatch

- [ ] one purpose, one seam or flow, dependencies written;
- [ ] one writer per file, dependencies explicit, no task needs an undeclared file;
- [ ] every module the steps import belongs to it or to a declared dependency;
- [ ] every edge has been probed against a live seam;
- [ ] the class is one of the four, and no single task owns both production files and model files;
- [ ] every surface the PRD lists has a construction task that builds it in its purpose or owned files —
      merely being mentioned does not count;
- [ ] one subagent can start from this file alone: the file says what the task does, why the task exists
      and how the code changes.
