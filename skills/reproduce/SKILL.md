---
name: reproduce
description: "Use when a known bug needs a machine-found trigger."
version: 2.1.1
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, debugging, reproduction, search]
    related_skills: [plan, implement, review, study]
---

# Reproduction — a machine-found trigger for a known failure

A failure whose trigger is unknown is a search problem wearing the costume of a reading problem. Reading the
code until the cause appears is an open-ended dig with no termination condition, no artefact and nothing the
next reader inherits, so the eight steps below convert the dig into a bounded search whose success and whose
failure are both observable.

**The run has one goal: confirm the source of the bug by search.** A reproducer is the evidence, and the
evidence is incomplete until the case is red on the unfixed commit and green on the fixed one. While the
confidence falls short of that, the main agent keeps searching: a dead end disproves one of the run's own
declarations, and the main agent returns to the step that declared it with the declaration changed. "Not
found" is a finding about the search, never a conclusion about the bug.

**The direction is the opposite of property-based testing, and the whole design follows from that
direction.** `property-based-testing` starts from a proposition and looks for an input that falsifies the
proposition — deduction. Here the failure is given and the trigger is sought — abduction. There is therefore
no proposition to falsify, so there is no oracle, and a search with no oracle runs until somebody switches the
search off. Steps 0 to 3 exist to manufacture that oracle, step 6 exists to prove the oracle discriminates,
and the remaining steps exist to make the result durable.

Three names cover this activity and they are not interchangeable:

| The object | Its name |
| --- | --- |
| The whole activity | search-based crash reproduction / automated failure reproduction, under search-based software testing |
| Directed at a chosen location or a reported stack frame | directed greybox fuzzing; the objective is seed distance to the target |
| The found input, minimised and kept | a reproducer; when what is violated is an invariant, the path that violates it is an error trace |

## What confirms the source

The source is confirmed when five artefacts exist, and each artefact closes one way the run could be wrong:

1. the fingerprint, red on a named commit, from a hand-built input;
2. the oracle, proved against a negative control that is a different failure;
3. the declared space, containing the step-0 input;
4. the ladder, maximised by the step-0 input;
5. the double-sided proof, red on the unfixed commit and green on the fixed one.

Four of the five name a way to be wrong, so anything short of five is an unconfirmed result. The main agent
says which artefact is missing rather than reporting the run as finished, because a search that stops at four
has certified a defect nobody has localised.

## When to use

- A failure is reported or observed, the trigger is unknown, and reading toward the trigger would be
  open-ended.
- A defect must be pinned before its fix, and no minimal input is known.
- A suite reddens intermittently and the failing shape has no name.
- An incident recurs and nobody can describe the path that reaches the incident.
- The same failure has been "fixed" twice without a reproduction, and the third attempt starts here.

## When not to use

- **The trigger is recoverable by reading in minutes.** Then read it, because search replaces inference
  rather than reading, and a search harness for a one-line trigger is a cost with no counterpart.
- **The space cannot be declared bounded** — real production traffic, a live adversary, a multi-day window.
  Instrument the system and replay production traces instead.
- **The failure is non-deterministic** — race, timing, GC, network reordering. Establish deterministic replay
  first (record/replay, fixed scheduler, single-threaded harness), because a search will happily find a run
  that reproduces once and call that the trigger.
- **The failure is not machine-observable** — "it feels slow", a judgement about a screen, a customer's
  discomfort. Observability comes first, and step 0 cannot start without it.

## Preconditions

- A commit where the failure is red, and a commit where the failure is green (usually the tag before the
  change). Step 6 needs both, and the green commit is easy to lose once the search begins.
- The ability to run the system locally under a frozen environment.
- The report itself: exception type and message, stack frames, error code, revert selector, assertion id, or a
  screenshot of the failing screen. The report is enough to write a fingerprint and never enough to write the
  input.
- The output is `<plan-dir>/bugs/BUG-<n>-<slug>.md`, built from `assets/BUG.md`, with one file per bug and a
  plan dir created when the bug has no plan yet.

## The eight steps

Each step names its artefact, its gate, and what the gate's failure means. The order is fixed because each
gate is the only place where that step's failure is detectable at all.

### 0. Freeze the failure into a red

The main agent writes the fingerprint — the exact observable that defines "reproduced": the exception type
with its message, the set of stack frames, the error code, the revert selector with its arguments, the
assertion id. Then the main agent builds one input by hand that reddens the fingerprint locally. That input
may be large, ugly and half-random, and it will not be kept, because the input exists to prove the failure is
red on this commit and to calibrate steps 3 and 4.

- **Artefact**: the fingerprint, plus the hand-built input and the commit it reddens.
- **Gate**: the hand-built input reddens locally, repeatedly, on a named commit.
- **Failure means**: the problem is observability rather than search. The main agent adds the probe and comes
  back, because a search whose target cannot be detected returns "not found" for every query and looks like a
  hard bug.

### 1. Write the discriminating oracle

The main agent turns the fingerprint into an executable predicate: not "an error occurred" but these frames,
and not "it reverted" but this selector with these arguments. The oracle must be narrow enough that a
**different** defect cannot satisfy the oracle.

- **Artefact**: one predicate over an execution, and the negative control it was proved against.
- **Gate**: a nearby but different failure returns false — a second bug's stack trace, another revert path,
  the same symptom on another code path, a refusal from a different branch. The main agent builds the control
  now rather than later, because a control built later confirms what is already believed.
- **Failure means**: every product of the following steps is contaminated and step 6 cannot run. The workflow
  usually dies here and dies silently, because a wide oracle reports "reproduced" on the first run and nobody
  argues with a green.

### 2. Declare the space

The main agent writes three declarations before any search begins:

- **Initial state** — machine-rebuildable and deterministic: empty account, fixed fixture, seeded database,
  pinned slot values, starting balance, clock at a literal instant.
- **Action alphabet** — which operations are permitted, each operation's parameter domain, and each bound with
  its reason. The alphabet is the part that is routinely written too narrow.
- **Frozen environment** — clock, timezone, randomness source, and every external dependency either mocked or
  pinned to a version.

The space must be small enough to search and wide enough to contain the trigger, and only the step-0 input
proves the second half.

- **Artefact**: the three declarations, in the bug record or the plan.
- **Gate**: the step-0 input lies inside the declared space. When the step-0 input does not lie inside the
  space, the declarations are wrong, and the main agent widens them until they contain it.
- **Failure means**: every "not found" from here on is unattributable. A narrow space fails silently and
  always: the search returns nothing, the suite stays green, and the defect is recorded as irreproducible.

### 3. Build the graded objective

A boolean oracle in a large space is hit by luck rather than by search, so the main agent replaces "is it
reproduced" with "how far from reproduction", as a ladder whose rungs are separately observable:

starts → reaches the target function → covers the target frame or basic block → reaches the failure site →
raises the target observable → fingerprint matches exactly.

Each rung needs a measurement that exists today: coverage, execution trace, a log line, a counter. The trade
the whole workflow makes is an open-ended reading exchanged for a declared space, a ladder and a budget, and
the ladder is where the trade is priced.

- **Artefact**: the ladder, with the instrument that reads each rung.
- **Gate**: the step-0 input scores the maximum. That score is the ladder's positive control, and without the
  step-0 input the search may be climbing a hill that does not contain the bug.
- **Failure means**: a flat ladder. The search degenerates into a random walk with extra steps, and a larger
  budget only makes the random walk longer.

### 4. Run the search, cheapest strategy first

- **Enumeration** — when the space is small (a few actions, a ten-member alphabet, finite value domains).
  Take the cartesian product, because completeness is free at this size and an evolutionary algorithm buys
  randomness that was not needed.
- **Constrained sampling** — space large, trigger shallow. Fix the seed, fix the budget and bound the
  generator; the generator rules in `property-based-testing` apply verbatim (sample primaries, compute derived
  fields, declare every bound).
- **Directed or evolutionary** — the trigger needs a long path: several steps, a cross-contract sequence, a
  rare branch. The ladder then becomes a fitness function, in one of the two published shapes: stack-trace
  similarity (EvoCrash) or seed distance to a target location (AFLGo).

Budget discipline: the main agent records the seed, records the budget and tries three different seeds. Three
empty runs do not justify a larger budget; three empty runs justify returning to step 2 or step 3, because both
ways of failing here — a narrow space and a flat ladder — present as "needs more runs".

- **Artefact**: the run record — strategy, seed, budget, and the outcome.
- **Gate**: a trigger, or three exhausted strategies each with the step the main agent returned to. A strategy
  ends at "not found" and the run does not, because a dead end disproves a declaration and the next attempt
  changes that declaration.
- **Failure means**: a local optimum, or an initial state that cannot reach the trigger. The reproduction
  literature reports both as search failures rather than as irreproducible defects, and that distinction is
  what this gate preserves.

### 5. Shrink

The first reproducer is always too large to read, so the main agent removes in order: actions (delta debugging
over the action sequence), then parameters (a thousand down to the smallest failing value), then state
(preconditions that turn out not to be needed).

- **Artefact**: the minimal reproducer, and the pre-shrink version kept as the audit trail.
- **Gate**: still red; each removed part, restored alone, either does not restore the failure or is not
  required by the fingerprint.
- **Failure means**: the pin is unreadable, so the next person re-derives it by hand and the saving is given
  back in full.

### 6. Prove it is that defect

A reproducer of *a* failure is not a reproducer of *the* failure, so the main agent runs the case both ways:
green on the fixed commit, red on the unfixed one. Where the fix is partial, reverting the missing part must
restore the red.

- **Artefact**: both observations, with commit ids, stored beside the case.
- **Gate**: both directions observed on named commits.
- **Failure means**: the case is still red after the fix and the symptom is a different defect. The main agent
  files the different defect, keeps both cases and returns to step 4 for the original, because a pin that
  outlives its fix is worse than no pin — it certifies a defect as covered.

### 7. Pin

The main agent commits the case with literal values rather than a seed whenever a literal exists, because a
seed resolves to different samples across generator versions and says nothing to a reader. A seed is kept only
when a draw is the sole handle on the shape, and then beside the version that produced it. The record carries
the input, the expected-wrong observation, the fingerprint, the space declaration, the ladder and the fix's
commit.

- **Artefact**: the committed case and its record.
- **Gate**: from a clean clone, red on the unfixed commit and green on the fixed one.
- **Failure means**: the pin exists only on the machine that made the pin.

### 8. Feed the answer back

Step 8 is the only step that makes the workflow a net gain: the main agent answers the question the search
was standing in for — **why did this need a search?** Which invariant was missing, which assertion was never
written, which boundary was undeclared, which state transition was legal and should not have been. The main
agent adds the declarative guard at that point so the class reddens at step 0 next time.

- **Artefact**: one landed guard, and the answer recorded in the same commit.
- **Gate**: the guard is in the tree and the reason sits beside it.
- **Failure means**: the cost of the dig has been converted into the cost of a search harness, and the next
  defect of the same shape pays again. The reproducer is not the product; the answer to "why was this not
  obvious" is.

## The bug report

Every confirmed bug gets one file, `<plan-dir>/bugs/BUG-<n>-<slug>.md`, built from `assets/BUG.md`. The main
agent writes the file when step 6 passes and completes the file at step 8, because the report is what
`pdd:plan` reads for a failure appearance, what `pdd:implement` builds against, and what `pdd:review`
re-checks.

The report answers four questions, and each question is a section:

- **what the bug looks like** — the manifestation, the fingerprint and the reproducer, in the words a reader
  who never saw the search can follow;
- **what the bug is** — the defect in one sentence, with the `file:line` that carries the defect and the
  expectation the defect breaks;
- **why it happens** — the mechanism by which the trigger reaches the defective line, and the guard that was
  missing;
- **what fixes it** — the smallest change that removes the mechanism, the guard that makes the class red next
  time, and what the fix does not cover.

A report that answers three of the four questions is a status update rather than a bug report, and a status
update sends the next phase back to the search.

## Failure-mode router

| Where it stops | The disease | The move |
| --- | --- | --- |
| 0 | not machine-observable | add the probe; no search yet |
| 1 | oracle too wide | narrow to frames and selectors; build the negative control |
| 2 | space too narrow | widen until the step-0 input fits |
| 3 | ladder flat | add the intermediate rung that is measurable |
| 4 | local optimum or plateau | split the objective, or re-declare the initial state |
| 5 | no shrink | delta debugging, and keep the pre-shrink record |
| 6 | still red after the fix | a different defect — file it, do not pin |
| 7 | does not reproduce from a clean clone | the environment is not frozen; return to step 2 |
| 8 | skipped | the dig was paid for and nothing was bought |

No row ends the run, because the router exists to change the next attempt rather than to close the case.

## What the gates buy

Every failure in this workflow is silent. A narrow space returns "irreproducible", a wide oracle returns
"reproduced", a flat ladder returns "not found", a partial fix returns "green, done", and an unshrunk pin
returns "committed". None of these raises an error and none appears in a diff, so the eight gates are the only
places where each is caught — which is why the sequence has a fixed order rather than a menu of techniques.

**No script accompanies this skill, deliberately.** Whether a space contains the trigger, whether a ladder has
a plateau, whether an oracle discriminates and whether a fix is complete are judgements over evidence the
search has already produced. A checker that scans a reproduction record for the word "gate" would pass on an
empty record, and anything the checker scored would be optimised against instead of the defect.

## Verification

- [ ] the fingerprint names frames, selectors or codes, and a hand-built input reddens the fingerprint on a
      named commit;
- [ ] the oracle returns false for a different failure, and that negative control is recorded;
- [ ] the space declaration contains the step-0 input, and each alphabet bound carries its reason;
- [ ] the step-0 input attains the ladder's maximum;
- [ ] every run records strategy, seed and budget, and three seeds were tried before any budget increase;
- [ ] the reproducer is minimal in all three dimensions, with the pre-shrink version kept;
- [ ] both directions of step 6 are recorded on named commits, or the case was filed as a different defect;
- [ ] the pin carries literal values where a literal exists, and reproduces from a clean clone;
- [ ] one guard landed with its reason beside it, or the omission is recorded as accepted;
- [ ] a run that has not confirmed the source names the missing artefact and the next attempt, and no "not
      found" is reported as a conclusion;
- [ ] the bug report exists at `<plan-dir>/bugs/`, and its four sections are filled from evidence the search
      produced rather than from inference.

## Handoff

- `pdd:plan` reads the report's §1 and §3: the fingerprint becomes a requirement's failure appearance, and
  the mechanism becomes the refusal path the plan has to close.
- `pdd:implement` implements the report's §4 against the pinned reproducer, and treats the pin as the
  acceptance.
- `pdd:review` re-checks the report's §2 and §3 against the code, and the double-sided proof in step 6 rather
  than the mere existence of a reproducer.
- `pdd:study` is what replaces step 2 when the space spans a codebase whose business branches are unread.

## References

- Soltani, Panichella, van Deursen, *Search-Based Crash Reproduction and Its Impact on Debugging*, IEEE TSE
  2018 — EvoCrash; fitness is code coverage, crash coverage and stack-trace similarity, and its failures are
  local optima rather than irreproducible defects.
- Derakhshanfar et al., *Botsing, a Search-Based Crash Reproduction Framework for Java*, ASE 2019 — the
  extensible form of the same idea.
- Böhme, Pham, Nguyen, Roychoudhury, *Directed Greybox Fuzzing*, CCS 2017 — AFLGo; seed distance to a target
  location, with crash reproduction named as an application.
- Zeller and Hildebrandt, *Simplifying and Isolating Failure-Inducing Input* (delta debugging), IEEE TSE 2002
  — the shrink in step 5.
- `assets/BUG.md` — the bug report: what the bug looks like, what the bug is, why it happens, and what fixes
  the bug.
- `property-based-testing` — the other direction of the same machinery: its generator, non-vacuity and
  regression-guard rules govern step 4's sampling leg and step 7's record.
