# Where an expected answer comes from

A case is worth its oracle: the expected value must come from the requirement, and a value read off the implementation proves only that the code equals itself. This file is useful when the outcome is not obvious from the requirement, and when a green test leaves open what it compared.

## Sources, strongest first

- **A value the requirement states**: a fee, a cap, a refusal class, a window, quoted from the person, the contract or the regulation.
- **A reference model**: an independent second implementation of the rule, simple enough to be obviously right — a table, a spreadsheet, a brute-force version.
- **An invariant**: a property that must hold in every state, checked after each operation rather than only at the end.
- **A metamorphic relation**: two runs whose outcomes the requirement ties — permutation, scaling, idempotence, monotonicity — which supply an oracle where no expected value exists.
- **A differential run against a second implementation or an earlier version**, valid only while both are believed to encode the same rule.

## What is not an oracle

- **The value the code just produced, stored as a golden file**, because the file then asserts the implementation's current behaviour and freezes a bug as correct.
- **A computed value that calls the function under test**, because the two sides then share the defect.
- **A hash, a timestamp or a file's existence**, because none of them excludes a way the answer could be wrong.
- **A mock's own configuration**, because the expectation was written from the same assumption as the code that reads it.

## When no oracle exists

- **The requirement is restated as an observable consequence**: a total, a count, a refusal, an ordering, a state that must not be reachable.
- **The residual risk is recorded**, naming the requirement that has no oracle and the reason no independent source exists.
