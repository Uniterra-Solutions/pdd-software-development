# REVIEW — <the requirement set in one line>

| Field | Value |
| --- | --- |
| Requirements from | <PRD path / issue / the user's words> |
| Evidence audited | <the tests, and the code they run against> |
| Date | <YYYY-MM-DD> |
| Coverage verdict | `pass` / `pass with findings` / `fail` — <one sentence> |
| Strength verdict | `pass` / `pass with findings` / `fail` — <one sentence> |

**Read this first.** <Two or three sentences: which requirements the evidence reaches, which it does not, and the one finding that decides whether the work can be believed. A verdict the reader has to assemble from the sections is a verdict the reader will assemble wrongly.>

## Findings

One block per finding, ordered by severity. A finding changes whether a requirement is established, or it is not a finding. A clean review writes "no findings" under this heading rather than leaving the section empty, because an empty section reads as an unfinished review.

### R-<requirement>-<n> · <the finding in one sentence>

| Field | Value |
| --- | --- |
| Requirement | "<the requirement, quoted from its source>" |
| Standard | objective \| no objective standard |
| Test | `<file> :: <test title>`, or `none` |
| Severity | critical \| high \| medium \| low |
| Confidence | confirmed \| unproven |

**What the evidence does.** <The requirement, what the test asserts, and what happened when the requirement was violated: the injected change, the command, and the test's colour at `file:line`.>

**Why it does not establish the requirement.** "<the requirement sentence, quoted verbatim>" — <the gap: no test, another behaviour asserted, an oracle taken from the code, an incomplete array, an over-claimed `k`. A clause is quoted rather than paraphrased, because a paraphrase of the rule is a different rule.>

**Impact.** <Which wrong implementation would ship, who meets it and when, and what it costs. State the consequence, because a severity word is not an impact.>

**Repair.** <The test to add or strengthen, and the command that would show the gap closed. The review stops at the suggestion: whoever owns the test opens the repair against this finding.>

## Unproven

| Id | Risk | What would prove it |
| --- | --- | --- |
| `R-<requirement>-<n>` | <the suspicion, in one sentence> | <the violation to inject, or the run that would settle it> |

## Evidence gaps

| # | Gap | Where | Consequence |
| --- | --- | --- | --- |
| G1 | <a requirement no test reaches, a test named for a requirement it does not assert, an array with no `k`> | <requirement, or `path:line`> | <the wrong implementation this gap would let through> |

## Unreviewed scope

- <which requirement or test was not audited, and why: no run, no oracle, or out of the evidence provided>
