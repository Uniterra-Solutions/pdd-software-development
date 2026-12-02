---
name: reproduce
description: "Use when a user reports a bug whose mechanism is still unknown."
version: 3.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, debugging, reproduction, search]
    related_skills: [plan, review, study]
---

# Reproduce — a machine-found trigger that confirms the source

The agent turns a reported failure into `<plan-dir>/bugs/BUG-<n>-<slug>.md` and a pinned reproducer that is red on the unfixed commit and green on the fixed one, by search-based crash reproduction: the failure is given and the trigger is sought, so nothing supplies an oracle and the run manufactures one.

## Input

- **The report** — the exception type and message, the stack frames, the error code, the revert selector, the assertion id or a screenshot — is enough to write a fingerprint and never enough to write the input.
- **A red commit and a green commit**, because the double-sided proof needs both and the green one is easy to lose once the search begins.
- **A machine-observable failure**, because a search whose target cannot be detected returns "not found" for every query and reads as a hard bug.
- **The fingerprint as an executable predicate**, narrow enough that a different defect cannot satisfy it, proved against a negative control built now — a second bug's stack trace, another revert path, the same symptom on another code path — because a control built later confirms what is already believed.
- **The declared space**: a rebuildable initial state, the action alphabet with each parameter domain and the reason for each bound, and the frozen clock, timezone, randomness and external dependencies, where the hand-built input must lie inside the space because that input is the only proof the space is wide enough.
- **A graded objective whose rungs are separately measurable**: starts, reaches the target function, covers the target frame or basic block, reaches the failure site, raises the target observable, fingerprint matches.
- **The conditions that make this a search rather than a reading**: a bounded space, deterministic replay and a machine-observable failure, because without them the agent instruments the system and replays production traces instead.

## Output

- **`<plan-dir>/bugs/BUG-<n>-<slug>.md`** is built from `assets/BUG.md` and answers four questions: what the bug looks like, what the bug is with the `file:line` that carries it, why it happens with the guard that was missing, and what fixes it with the guard that makes the class red next time.
- **Five artefacts confirm the source**: the fingerprint red on a named commit from a hand-built input, the oracle proved against a different failure, the space containing that input, the ladder maximised by that input, and the proof red on the unfixed commit and green on the fixed one — and a run short of five names the missing artefact instead of reporting a result.
- **The search runs cheapest strategy first**: enumeration when the space is small, constrained sampling when the space is large and the trigger shallow, directed or evolutionary search when the path is long, where the ladder becomes the fitness function.
- **Every run records its strategy, seed and budget**, and three seeds are tried before any budget grows, because a narrow space and a flat ladder both present as "needs more runs".
- **The reproducer is minimal in actions, parameters and state**, and the pre-shrink version is kept as the audit trail.
- **The pin uses literal values wherever a literal exists**, and a seed survives only beside the generator version that produced it; from a clean clone it is red on the unfixed commit and green on the fixed one.
- **A case still red after the fix is a different defect**: the agent files it, keeps both cases and pins neither as the original.
- **One declarative guard lands beside the pin with its reason**, answering why the defect needed a search, because the reproducer is not the product.
- **"Not found" is never the conclusion**: a dead end disproves one of the run's own declarations, and the output names the declaration that changed.
