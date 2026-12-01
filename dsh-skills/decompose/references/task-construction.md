# Construction tasks (construction)

**Definition**: add one observable behaviour that did not exist before. **Serves `REQ-F` only.**

Architecture requirements (`REQ-A`) do not produce construction tasks: refactoring and removal
achieve an architecture requirement, and the C check / architecture check decides whether the
requirement holds. If the purpose of a "construction" task can only be written as "make some piece
of code conform to a structural rule", the task is a migration task, and the purpose sentence is
rewritten as one before the task is dispatched.

## When to use

- Some flow in the PRD has a command, state or guarantee that is not yet implemented.
- Some surface becomes usable for the first time.

## Not this class

| Situation | Should be classified |
| --- | --- |
| Changing existing behaviour | Not construction. The model of the original flow must be updated, and usually a new `REQ` is needed |
| Moving code from A to B | Migration |
| Making anything disappear | Removal |
| Establishing a check or model for new behaviour | Verification, and after the construction has been accepted |

## What to write in the file

The file answers three questions before the fields below: what the task does (its observable change and
its boundary), why the task exists (the requirement quoted from the PRD, the failure the requirement
prevents, and why these files are one seam), and how the code changes (the current call path with
`file:line`, and the design the change introduces). The fields below are the class-specific detail that
completes those three answers.

1. **Purpose** — one newly appearing observable result. Two independently shippable results are two
   tasks.
2. **Seam** — the entry point this class of task **creates** (`file:function`, route, command).
3. **Files owned** — the minimal sufficient set for one behaviour: the source file and the
   supporting pieces the behaviour directly needs (types, migration, config, registration entries)
   belong to the same task.

   **A seam must name its constructor path, not only its signature.** "Expose
   `run_one_turn(&mut World, ..)` for the models" is not a seam until the seam says how a caller
   *obtains* a `World`. In one cut the receiver was a live struct of thirty fields whose only
   constructor was the boot's dialling literal, with an async-only transport underneath: the
   signature was fine, the entry was impossible, and the executor found the gap instead of the
   planner. If exposing a type needs a constructor that does not exist, that constructor is part
   of the task — and if building the constructor would mean a second boot, the task is a refactor
   of the receiver, not a door on top of the receiver.
4. **Steps** — each step does one thing; the last step makes the surface reachable from a real
   entry point.
5. **Boundary** — boundaries that must be handled at write time; list only those the PRD specifies
   as changing business results (nothing to do, upper limit, duplicate, out of order, bad input,
   interruption).
6. **Refusal** — the named refuse class, and its corresponding behaviour.
7. **Untouched** — explicitly state what will not change. If your change invalidates an existing
   assertion, list the assertion in the report, and handle the assertion in the same task per the
   removal rules of `ownership-rules.md`.
8. **Flow it feeds** — which flow the task adds commands to. The feed line gives the verification
   task something to model.

## Writing rules

- One task, one new behaviour.
- Do not split "make it compile", "hook it up to the registry", "add the types" into separate tasks
  — the three are parts of one behaviour.
- The design is settled in the file: the structure, the call path and the existing helper to reuse.
  "Read the code and decide" is a missing design, not a scope statement.
- The task file contains no checks, no models, no pin.
- If two new behaviours must change the same file at the same time, the two behaviours share one
  seam: merge the pair into one task, or do one shared prerequisite first (the shared prerequisite
  is itself construction).
- Describe up to "a subagent can start work without reading other task files"; state the seam, the
  boundaries and the approach against the current code, and leave naming and mechanical detail to the
  subagent.

## Report on completion

- The added observable behaviour (what the caller now sees).
- The file list, item by item against `Files owned`.
- Deviations from this file and the reasons.
- Which flow the added commands belong to, and whether any refuse class is not yet implemented.

## Failure shapes

- **Purpose written as internal structure** ("add XxxService") → the surface is still unreachable;
  rewrite the purpose.
- **Two tasks changing one registry at the same time** → a shared prerequisite is missing.
- **A check slipped into a construction task** → the check conflicts with the verification phase,
  and no one owns the check at removal time.
