---
name: brainstorm
description: "Turns a half-formed request into the user's own statement in the user's words, plus the record of how that statement was reached, holding no opinion and supplying no answer. Use when the request is too unclear to plan, and questions must make it observable."
version: 3.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, planning, socratic, questioning, record, clarification]
    related_skills: [plan, visualize]
---

# Brainstorm — the request, clarified before it becomes a PRD

## Context

- **The user's words, turn by turn**, preserved verbatim, because a paraphrase in the record becomes a claim the user never made and then a requirement.
- **The plan directory**: read `BRIEF.md` before resuming an existing directory, and continue the `qa.md` numbering rather than renumbering.
- **`references/question-patterns.md`** as a map of moves to consult when the last answer did not open the next door, never as a queue to work through.
- **`references/writing-rules.md`** for the record's voice.
- **The abstract layer**: count the nouns a person outside the field must look up, tolerate one, and rewrite the question at two, because a question asked inside one profession has already chosen the answer's vocabulary.

## Goal

`<plan-dir>/notes/` holds `BRIEF.md` with the topic in one line, the opened date, the open threads and the file index; `qa.md` with the append-only transcript; and `summary.md` with what the topic establishes.

`summary.md` carries three parts: **Established** with each statement tagged by the exchange it rests on, **Not yet established** with what blocks each question, and **Term usage** with the user's own definition of every load-bearing term.

The session closes on four tests: every term is defined or marked primitive, every claim names what would falsify it, every open question has a name and a next one, and the user restates the topic in about a minute unaided.

## Constraints

- **One question per turn**, because a turn carrying two receives an answer to the easier one and loses the harder one silently.
- **No "why" question**, no two unknowns in one sentence, and no question that contains its answer, because each measures something other than the thought behind the request.
- **Every `A` preserves the user's wording**, with a gloss beside the original and marked, and a `Reading` labelled as the recorder's.
- **The only reflection is a mirror**: one declarative sentence naming what the answer established, handed back for correction before the next question — because a reflection that agrees teaches the user nothing.
- **A negative sentence carries its debt**: build the strongest version of the negated position first, then the observation that breaks it, then what follows.
- **No sentence is an imperative, a rhetorical question or a "we should"**, because the record is description rather than argument.
- **`notes/` carries no `REQ-F` and no acceptance criterion**, because those belong to `pdd-plan`.
