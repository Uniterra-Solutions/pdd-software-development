# What makes a test hold a claim

A test holds a claim only when a wrong implementation reddens it, and the sections below state what that requires of one assertion, of the array behind a claim, and of the two legs that make a case a counterexample. This file is useful while a test is being written or strengthened and while a suite that calls itself exhaustive is being audited.

## The assertion demands the required behaviour

- **Red on today's code is what makes a finding**: a green test only describes the defect, stays green after the fix, and blocks nothing.
- **An assertion names the value or behaviour the requirement states**, not the value the implementation currently emits.
- **An assertion avoids implementation detail** — shape, symbol existence, call counts — unless the requirement demands that detail.
- **An assertion carries one claim**, and a second claim joined with `and` is a second assertion.
- **A relaxed domain proves nothing**: a domain narrowed until the test goes green leaves a claim that is trivially true, which equals no test.

## Strengthening before adding

- **The existing test on the seam comes first**, because a hollow test left in place beside a new one gives one behaviour two assertions that then drift apart.
- **A test is strengthened in place when its assertion, fixture or seam is hollow**, and the shapes of hollow are in `references/hollow-tests.md`.
- **A test is added only when the existing seam, level or fixture structurally cannot hold the case**, which is not the same as the change being troublesome.
- **An added test sits at the functional location of the behaviour** and follows the repo's naming convention.
- **Strengthening costs no file count** and turns a test that was green while proving nothing into a real guard, whereas every added file must be maintained in all the later work on that seam.

## The `k`-audit of an array

A counterexample proves something only if the array that produced it carried the claim, and seven checks decide that for a `verification` A task.

- **The `k` recomputes**: the longest conjunct of the transcribed decision table equals the `k` the harness declares, and a declared `k` below the table's own fan-in turns a bounded claim into a false one, which is the highest severity.
- **PTEST reconciles**: the row count equals the term count, each row carries all of its own term's literals positive and every other term's literals negated, and a missing or duplicated row is a construction error rather than a style issue.
- **A negative row names a class**: every NTEST row's expectation is a class from the table, and "an error", "failed", or a blank cell is a finding because an unnamed refusal cannot be pinned by anything.
- **The matrix is complete**: every `(operation × state)` cell the flow declares appears in some row.
- **Boundaries appear**: every declared class boundary appears in at least one row per variable, and a variable with a single class is a sample wearing a partition's name.
- **The negative control bites**: a mutated literal in the reference model reddens the suite and the restored model greens it, and the recorded mutation is what shows the suite is not certifying air.
- **The report's claim is scoped**: "exhaustively tested" without `k` is an over-claim and a finding on its own, whatever the run did.

The one thing these checks cannot see is a wrong table, because the oracle is free here — every row of one array expects the same outcome — so a table transcribed from the implementation passes all seven and hands back a portrait of the implementation. The table is the requirement's decision table and the transcription is readable against it line by line, because a table generated from the code is a self-certification, and self-certification replaces this method's flakiness with silence.

## The red leg and the green leg

- **The red leg runs the test on the code under review** and yields the failure output with its minimal input, because a test nobody has seen fail is evidence of nothing.
- **A failure from a decision-table array is already minimal**, because its literal assignment is the claim, while a hand-written sequence shrinks to the shortest sequence and the smallest parameters that still fail.
- **The green leg applies a minimal temporary fix** and confirms the test goes green, and the case is a counterexample only when both legs hold, because a case whose green leg fails is a defect in the test rather than in the code.
- **The green leg's fix is temporary**, because a fix left in place turns the evidence into an implementation and the next reader cannot tell which part was the experiment.
- **Each finding is reproduced with its own fixture**, because a fixture inherits no budget or clock already exhausted by the previous one.

## Coverage of the cases

The cases at minimum are every legal and illegal state transition of the flow plus the boundaries the requirement names, and the catalogue they come from is in `pdd:verify`'s `references/adversarial-cases.md`.

## Ownership of a new test

- **A test added or strengthened answers which flow it belongs to and which `REQ-F` it corresponds to**, because a test without an owner has no one maintaining it later and no one daring to delete it — which is where "tests only grow, never shrink" comes from.
- **A test named after a task id, or placed in a review-only directory**, is never collected by the product gate, so it guards nothing and disappears with the directory.
