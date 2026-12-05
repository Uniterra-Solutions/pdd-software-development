---
name: explain
description: "Turns a PRD into EXPLAIN.md, which tells a non-engineer what the plan does, why it does it and how, in one metaphor taken from the reader's own work. Use when the user keeps asking about the same requirement and needs the task explained."
version: 4.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, communication, explanation, metaphor, prd]
    related_skills: [plan, review]
---

# Explain — the plan, in the reader's world

## Context

- **`PRD.md` in full**, and `REVIEW.md` where one exists, because an explanation written from a summary drops a promise without saying so.
- **The reader**: who they are, what they already know, and which decision they are being asked to make.
- **One metaphor domain from the reader's week** — customs, a bank counter, a warehouse, a kitchen, a post office — that has a gate, a pass, a ledger, a refusal and a rule from above, because a domain that is software in costume fails the test.
- **The limit of that domain**, written down before the first metaphor sentence.
- **The role map**: every actor, stored thing, permission and record gets one row naming its metaphor role, its plan object and its id; an entity with no honest role stays in plain prose.
- **`references/plain-language.md`** for the jargon banlist and the metaphor tests, and **`assets/EXPLAIN.md`** for the document's shape.

## Goal

`<plan-dir>/EXPLAIN.md` carries three sections in order:

1. **What changes in the reader's world.**
2. **Why** — the cost of today, the outcome, and each decision with what it gave up.
3. **How** — the pieces, who does what, what must finish before what, and what will be checked.

Every promise in the plan appears, grouped by area rather than by requirement id, because a missing promise is a defect the reader cannot detect. A check is described as planned until it has run, and a refusal stays a refusal with its actor, its condition and what that actor sees. One metaphor domain serves the whole document, and its limit is recorded under "where the picture stops".

## Constraints

- **No sentence carries a banlisted term**, every number keeps its unit and its source, and a quoted original appears once with its plain gloss.
- **Every reason the plan never gave is marked "(inference)"**, because the explanation carries the plan's reasons and the agent's reasons are labelled as the agent's.
- **The agent gives no verdict**: what is required, what it costs and when the choice would be wrong are explanation; a recommendation is offered separately and labelled.
- **An unexplainable requirement lands in the last section**, "what this explanation does not answer", rather than under a fluent paragraph that invents a mechanism.
- **The metaphor survives a pressure test**: reverse a step, run it at empty and at full, do the same thing twice, and stop it halfway — because a metaphor that only works in the happy path teaches a false picture.
