---
name: review
description: "Writes REVIEW.md, which states for each requirement whether a test would fail if the requirement were false, and why not where none would, judging the evidence rather than the code. Use when the code must be reviewed: do the implementation and its tests establish the requirement?"
version: 6.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, review, testing, adversarial]
    related_skills: [verify, plan]
---

# Review — whether the tests establish the requirements

Review is the meta layer. `pdd:verify` writes tests that prove or disprove a requirement; Review judges whether **those tests** can decide anything at all. It changes no code, no plan and no test.

## Context

- **Every requirement in the form the user gave it** — a PRD, an issue, a message, a dictation — because a test is audited against what the user asked for rather than against what the code does.
- **The tests that claim to establish each requirement**, with the code they run against and the command that runs them.
- **The map from requirement to test**: which case would fail if this requirement were false, because a requirement with no such case has no evidence.
- **The evidence each test carries**: the violation that was injected and the test that reddened, the array with `k` declared, the oracle and where it came from.
- **`VERIFY.md` where one exists**, because its per-requirement verdicts are the claims under audit.
- **The standard each requirement carries**: a counterexample decides an objective requirement, while a rule read against the test decides a requirement with no oracle (`pdd:verify`'s `references/subjective-requirements.md`).
- **A brief that states no hypothesis**, because a reader who is told what to find stops searching and starts confirming (`references/independent-verdict.md`).
- **The reference files**: `references/test-strength.md` for what makes an assertion, an array and a counterexample hold a claim, `references/hollow-tests.md` for the test a wrong implementation still passes, `references/finding-schema.md` for the fields a finding must record, and `references/independent-verdict.md` for what preserves an independent verdict.

## Goal

`<plan-dir>/REVIEW.md` is built from `assets/REVIEW.md` and carries two verdicts:

- **`coverage`** — every requirement has a test that would fail if it were false.
- **`strength`** — every such test demands the required behaviour.

The run fails when either verdict fails, and no finding is downgraded because the code looks correct. Alongside the verdicts the document carries the proven findings by severity, the `unproven` risks and the unreviewed scope.

## Constraints

- **Every finding is about the evidence rather than the code**: a requirement with no test, a test that asserts something other than the requirement, an oracle taken from the implementation, an array that omits a class, a `k` that is over-claimed, or a test that stays green under the violation the requirement names.
- **Every objective finding names the violation that produced it**: the requirement says what must never happen, the violation is injected, and the test either reddens or it does not.
- **A mutation is reverted from a copy** (`cp f /tmp/f`), because `git checkout --` restores HEAD and destroys the uncommitted test under audit.
- **A judgement about a test is argued from the requirement and the test's own text with the line named**, because "this test looks weak" is a preference that can be neither refuted nor repaired.
- **A requirement no test reaches is listed as unreviewed with its reason**, because a silent gap reads as coverage.
- **The review changes no code, no plan and no test**: the repair belongs to whoever owns the test.
