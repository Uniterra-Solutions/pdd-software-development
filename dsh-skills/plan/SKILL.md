---
name: plan
description: "Use when the request is roughly clear, and a PRD must close the few questions that remain."
version: 3.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, planning, prd, requirements]
    related_skills: [review, explain]
---

# Plan — a PRD a business owner can argue with

The agent turns a request into `<plan-dir>/PRD.md`, which states every requirement the user gave, once, at the level a business owner can dispute, and leaves out everything the code already answers.

## Input

- **The request in the user's words**: the agent keeps it unedited, because a request re-stated by the agent has already lost the requirement.
- **The business answers**: the agent takes who acts, what moves and which movement is irreversible, when the system refuses and what the refused party sees, what must never happen, and which numbers the business commits to with the authority behind each — from the user and from documents, never from the tree.
- **The repo facts that change a business judgement**: the agent reads only an external promise the change would break, a compatibility burden with real cost, and an existing refusal whose meaning must survive.
- **The decisions earlier plans recorded**: the agent reads the plan dir's siblings, because a live decision constrains this one and a silent re-decision is a defect.
- **The observation each requirement will assert**: the agent runs the seam once with a hostile input, because a requirement written against inferred behaviour fails on day one or promises what the code never made.
- **The open questions in `notes/summary.md`**: the agent closes each one by a decision or by the user, because the PRD carries no open question into the build.
- **Both sides of every parity rule**: the agent enumerates each side as a set and boots the app for the authoritative side, because grepping route files misses decorated prefixes and placeholder routes (`references/parity-requirements.md`).
- **`assets/PRD.md`**: the template supplies the document's shape, and the agent deletes every placeholder it fills.

## Output

- **`<plan-dir>/PRD.md`** sits at `.plan/<DD-MM-YYYY>/<slug>/` unless the repo has a convention, and the agent writes it in the project's working language with the operators' nouns for business terms.
- **Every flow states six things**: its trigger, its normal path, its refusal with the actor, condition, class and visible outcome named, the boundaries that change the business outcome, what must never happen, and the surface where a business person sees the outcome holding.
- **Every requirement carries one claim and one kind**, and the acceptance method decides the kind: `REQ-F` for an observable behaviour, `REQ-A-C` for a rule a command decides, `REQ-A-J` for a structural position only a named ruling decides.
- **Every `REQ-A`**: the agent measures the rule in the tree before writing it, because a rule already violated today takes a relative baseline that freezes the named violations and forbids the list to grow.
- **Every performance requirement carries three parts**: the measurement method with a median baseline, the target budget, and the structural change that produces the gain, because "faster" can be neither accepted nor rejected.
- **Every decision records the alternative it beat and what the choice cost**, because a record with no cost is a description.
- **Every number carries its unit and its authority or its measuring command**, and a scan-based count carries the exclusion rules that produced it.
- **Every sentence has one reading**, and where two readings exist, the actor, the moment or the case that separates them is written.
- **The document names no flag, schema key, file path, module layout, endpoint table, timeout or test design**, because the tree answers those and a constant written as a requirement hands the implementer a micro-decision dressed as one.
- **The agent sweeps the finished draft with greps for flags, environment variables, backticked lowercase terms and `a/b` paths**, and replaces each hit with the noun the operator would use, because those tokens arrive by default while the agent thinks about the surface.
- **No open question survives**, and every decision the agent defaulted is marked vetoable with the reason its alternative lost.
- **The handover section names `pdd-review`**, which judges the delivered code against this document.
