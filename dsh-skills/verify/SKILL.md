---
name: verify
description: "Use when a requirement must be verified against the code."
version: 1.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, verification, testing, requirements]
    related_skills: [plan, review]
---

# Verify — every requirement, shown to hold or shown to fail

The agent turns a set of requirements plus the code that should satisfy them into `VERIFY.md`, which states for each requirement whether the code satisfies it and the observation that decided it. The instrument is quasi-exhaustive testing for a requirement with an objective standard, and a rule read against the code for one without: the space is partitioned, exercised at its boundaries, and left with a named residual risk.

## Input

- **Every requirement in the form the user gave it** — a PRD, an issue, a message, a dictation — because a requirement restated by the agent is already the agent's requirement.
- **One checkable claim per requirement**, written before any case runs as the condition, the input or state it quantifies over, and the observation that would show it false, because a requirement too vague to yield one is put to the user as a question rather than guessed.
- **The standard each requirement carries**: a run decides an objective requirement, while a rule read against the code decides a requirement with no oracle, such as a placement, a coupling or a code smell (`references/subjective-requirements.md`).
- **The code that should satisfy each requirement**, with the entry points, the seams and the call chain a requirement travels.
- **The environment that makes a run reproducible**: a fixed clock, seed, fixture and data set.
- **The existing tests**, as evidence to reuse and to distrust, because a test that passes does not say what it asserts.
- **The reference files**: `references/quasi-exhaustive-testing.md` for the space and its stopping rule, `references/oracles.md` for where an expected answer may come from, `references/adversarial-cases.md` for the boundaries a behaviour breaks at, `references/subjective-requirements.md` for requirements that carry no objective standard.

## Output

- **`<plan-dir>/VERIFY.md`** is built from `assets/VERIFY.md` and carries one verdict per requirement: `satisfied`, `violated`, or `unverifiable` with the observation that decided it.
- **Every verdict rests on an executed observation or on a walk that names the code it read**, and a case never executed is `unverifiable` rather than assumed.
- **Each requirement's space is partitioned before it is sampled**: the classes over which the outcome is claimed constant, the boundaries between them, the sequences and states, and the combinations worth exercising, with the dropped combinations named (`references/quasi-exhaustive-testing.md`).
- **Every expected answer comes from the requirement rather than from the code** — a stated value, a reference model, an invariant or a metamorphic relation — because a value taken from the implementation proves only that the code equals itself (`references/oracles.md`).
- **Every case can fail**: a violation injected into the code reddens it, and a case that stays green under a wrong implementation is recorded as no evidence.
- **A requirement that quantifies over a class is exercised at its boundaries and in its interior**, because one representative is a point and a point says nothing about the class.
- **A requirement with no objective standard is settled by a rule and a walk**, never by a green run: a constraint carries a check that bites, and a judgement carries the rule, its scope, the violation it looks like and the files the walk read (`references/subjective-requirements.md`).
- **A requirement no observation can reach is `unverifiable` with its reason**, because a silent gap reads as coverage.
- **The cases that established the verdict are kept in the tree and named in the report**, because `pdd-review` audits whether they establish anything.
- **The residual risk is stated**: the classes not exercised, the combinations dropped, and the requirement with no oracle.
- **`VERIFY.md` names `pdd-review`**, which judges the evidence rather than the code.
