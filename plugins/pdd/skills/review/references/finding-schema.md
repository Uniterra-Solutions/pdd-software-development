# What a finding must record

A finding says the evidence does not establish the requirement, and each field below exists because omitting it changes one decision about that claim. This file is useful while a finding is being written, and while a report is being read against the evidence it cites.

## The fields

```
id:         R-<requirement>-<n>
requirement: <the requirement, quoted from its source — PRD, issue or the user's words>
test:       <test file :: test title, or none when no test reaches the requirement>
clause:     <the sentence of the requirement the test fails to establish>
expected:   <what the requirement demands>
actual:     <what the test actually checks, and what it does when the requirement is false>
violation:  <the change injected, and whether the test reddened> (required for an objective requirement)
command:    <the command that was actually run>
line:       <path:line of the assertion, the oracle or the missing case>
severity:   critical | high | medium | low
confidence: confirmed | unproven
```

## The two standards demand different evidence

| Requirement | Must have | Not accepted |
| --- | --- | --- |
| objective | the injected violation, the command, and the test staying green where it should have reddened | "this test looks thin", a coverage percentage, a test that was never run under a violation |
| no objective standard | the rule quoted, its scope, and the `line` in the test that shows the gap: an assertion on a mock, an expected value regenerated from the output, a name the test does not earn | "not good enough" without a rule, a preference about test style, a judgement that names no code |

- **The evidence has the shape of its standard**, because a mutation and a walk answer different questions and neither substitutes for the other.
- **A finding whose scenario was never run is `unproven`**, and it is recorded in its own list rather than among the proven findings.
- **A finding names the requirement rather than the code path**, because the audit asks whether the requirement is established, not whether the code was touched.

## Severity

- `critical` is a requirement whose violation ships: a wrong result, data loss, a security hole, or an invariant no test would catch.
- `high` is a requirement with no test that could fail, or a test whose oracle came from the implementation.
- `medium` is an assertion that holds for the happy path and not for a refusal or a boundary the requirement names.
- `low` is proven and costs nothing today: a name, a redundant case, a test that duplicates another's evidence.

## The gap layer

A finding at this layer names a defect in the evidence set rather than in a test: a requirement with no test, a test named for a requirement it does not assert, an array with no `k`, a suite that exercises the class at one representative, a `VERIFY.md` verdict whose case is not in the tree. The `line` field points at the requirement or the test, and `test` may be `none`.
