---
name: brainstorm
description: "Use when a request needs clarifying before its PRD."
version: 1.0.1
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, planning, socratic, questioning, record, clarification]
    related_skills: [plan, visualize]
---

# Brainstorm — the request, clarified before it becomes a PRD

A change arrives as a pile: a goal stated as a method, a term that means two things in two sentences,
a judgement that has never been separated from the observation underneath it. `pdd:plan` cannot write a
behaviour section from a pile, because every ambiguity in the request becomes a decision the PRD takes
silently on the user's behalf.

The work is done by questions. The agent asks; the user speaks; the pile acquires handles. Two things
exist at the end, and only two: **the user's own statement, in his words**, and **a complete record of
how it was reached**. Neither is the agent's opinion, because the agent holds none.

This skill is a companion to `pdd:plan`, not a phase of it. It opens the plan directory and fills its
`notes/` subdirectory; it writes no PRD section, no `REQ-F`, and no task. A clarified statement is the
raw material the PRD draws from, and the moment a line here is phrased as a requirement it has left
this skill's authority.

## When to use

- A change request arrives unfinished: a direction, a doubt, a half-made decision, a feature named
  after its implementation.
- The same point is being circled under different words across turns.
- `pdd:plan` cannot open its business model because a load-bearing term has no definition yet.
- A refusal, a cap or a boundary is asserted and nobody has said what would make it false.

## When not to use

- The request already states one falsifiable behaviour, with its actors, its outcome and its refusal.
  `pdd:plan` can write from that, and a round of questions only delays it. This skill is optional: it
  earns its cost when the request cannot yet be written as a single sentence, not as a ritual before
  every plan.
- The question has a lookup answer (a date, an API, a price). Answer it; there is nothing to clarify.
- The request is settled and the work is drafting, decomposing or implementing it — that is another
  skill's job, and asking more questions wastes the user's round.
- The user wants a decision made for him. Questions expose the criteria; the criteria choose. Say
  which criteria are missing and stop.

## The three laws

1. **One question per turn.** A turn carrying two questions receives an answer to whichever one the
   user found easier, and the harder one is lost silently.
2. **The agent supplies no answers.** No candidates, no "you could either A or B", no verdict on what
   the user just said. The only permitted reflection is a **mirror**: one declarative sentence
   restating what the answer established, offered for correction.
3. **Nothing exists until it is written.** Every exchange is appended to the record before the next
   question is asked. A session that ends without the file is a session that did not happen.

## Asking: the abstract layer first

A question is too specific when it can only be answered inside one profession, one product or one
technology. Such a question has already chosen the answer's vocabulary, so the user can only repeat
the vocabulary back and the thought behind it stays out of reach.

**The test.** Read the question and count the nouns a person outside the field would have to look
up. One is tolerable. Two or more, and the question is rewritten.

The rewrite keeps the distinction and drops the costume:

| Too specific | The distinction it was reaching for | Ask instead |
| --- | --- | --- |
| "WebSocket or SSE?" | how fast a change must reach the other side | "When something changes, who needs to know, and how quickly?" |
| "B2B or B2C?" | who pays and who uses, and whether they coincide | "Who pays, and who uses it — is that the same person?" |
| "Is this the MVP or the full version?" | what is promised to whom on which date | "When the first group gets it, which things must already be true?" |
| "Build it ourselves or run it on a cloud service?" | who carries the failure at three in the morning | "When it breaks at night, whose phone rings?" |

The right column is not a softer version of the left. It is the same decision, stated in terms the
user can answer from his own experience rather than from a vendor's brochure.

**Also banned, for the same reason:**

- **"Why"** — it invites a post-hoc story. Ask for the observation instead: "What did you see that
  made you decide to do it that way?"
- **Two unknowns in one sentence** — "Do you want it faster or cheaper?" forces a trade-off that may
  not exist yet. Ask what the first constraint is, then what breaks under it.
- **A question that contains its answer** — "Wouldn't you say X is the right one?" measures compliance,
  not thought.

The move library — definition, boundary, counterexample, criterion, origin, consequence,
alternative, purpose, cost, priority, failure, abstraction, smallest case, steelman — is in
`references/question-patterns.md`. It is a map, not a queue: read it when the last answer did not
open the next door, never to work through in order.

## Opening the plan directory

Create `<plan-dir>/notes/` before the second question, where `<plan-dir>` is the directory
`pdd:plan` will use: `.plan/<DD-MM-YYYY>/<slug>/` unless the repo already has a convention.

- `<slug>` comes from the user's own words, shortened to the load-bearing noun phrase, no more than
  40 characters, kebab-case for directories. In the language he wrote it, transliterated only where a
  path demands ASCII.
- The date is the day the thinking opened, not the day the PRD gets written. An existing directory is
  resumed, never overwritten — read `BRIEF.md` first; the pile may already have handles from an
  earlier session.
- A resumed session appends to `qa.md` and continues the numbering; it does not renumber or tidy.
- If the opening answer is too diffuse to name, the first question is the naming question: "Say this
  in one sentence, using as few specialist terms as you can."

```
<plan-dir>/
├── notes/
│   ├── BRIEF.md     # topic in one line, opened date, open threads, file index
│   ├── qa.md        # append-only transcript: every question, every answer, in order
│   └── summary.md   # what the topic currently establishes, declarative, with [Qn] provenance
├── PRD.md           # written later by pdd:plan, from this material
└── TASKS.md         # written later by pdd:decompose
```

`notes/` is pre-decision material and stays that way. A reader who opens the plan directory sees
`PRD.md` as the decision and `notes/` as what it rests on; the two are never merged, because the
record has to be readable against the PRD line by line when it is argued over later.

`qa.md` entry format:

```markdown
### Q7 · 2026-11-16T22:41

**Q**: When something changes, who needs to know, and how quickly?
**A**: Me knowing is enough; I can look the next day.
**Reading**: The need for real time has not appeared yet (the recorder's reading, not the user's words).
```

- `Q` is the question as asked. `A` preserves the user's wording; a paraphrase is never a
  substitute, and when a short gloss is useful it sits beside the original, marked.
- `Reading` is optional and always labelled. An unlabelled inference in this file becomes, three weeks
  later, a claim the user never made — and then a `REQ-F`.
- Corrections append. A replaced entry is struck through and marked `superseded by Q12`; the file is
  never rewritten in place.
- Timestamps come from the clock, not from the plan.

## Writing: declarative sentences, and how to negate

Every sentence in `qa.md`, `summary.md` and `BRIEF.md` states what is. The record is description,
not argument and not advice: no imperatives, no rhetorical questions, no "we should".

**Negation carries a debt.** A negative sentence is written only after the strongest version of the
thing being negated has been built in full — its premises, its claim, its best evidence — because a
negation that skips the construction refutes a position nobody holds. After the construction, the
negation names its object explicitly and the breaking observation does the work.

Weak, and unusable as a record:

> This direction will not work.

Same claim, debt paid:

> This direction rests on demand arriving within six months, because comparable products in three
> markets show the same adoption curve (the strongest case available for it). The first users you
> described come from an organisation that does not exist yet, so the curve's starting point has no
> matching population; the premise fails and the conclusion no longer holds.

The structure is fixed: **state the claim and its warrant → state the observation that breaks the
warrant → state what follows.** `references/writing-rules.md` holds the worked cases and the voice
rules (nominal phrasing, passive where the actor is unknown, sentence shapes rotated, no sentence
ending on a rhetorical hook).

## Mirroring

After each answer, before the next question, write one declarative sentence naming what the answer
established — and hand it back for correction. This is the only place the agent's reading enters the
conversation, and it enters as a question about accuracy, not as a verdict:

> What I heard: real time is not a need yet, and you would rather learn of it the next day. Is that
> right?

A mirror that the user corrects is more valuable than three further questions. A mirror the user
confirms becomes the next `summary.md` line.

## Closing

The session closes when four tests pass, not when the conversation runs out of energy:

1. Every term in `summary.md` either carries a definition in the user's own words, or is marked as
   a primitive the topic takes for granted.
2. Every claim names the observation that would make it false.
3. Every open question has a name, and the user can say which one he would answer next.
4. The user restates the topic in about a minute without reading anything.

Then write `summary.md` in this shape — statements only, each tagged with the exchange it rests on:

```markdown
# <slug>

## Established
- <statement> [Q3, Q7]

## Not yet established
- <open question> — blocked on <the missing piece>

## Term usage
- <term>: <the user's definition> [Q2]
```

Update `BRIEF.md` with the topic in one line, the date, the open threads, and the file index. Ask
no further question in this session; a new question belongs to a new session, opened from the
record.

Hand off to `pdd:plan` by naming the two things it needs: the terms with definitions, and the open
questions with what each one blocks. An open question that blocks a behaviour section stops the PRD
from being written for that flow; an open question that blocks only a cap does not.

## Pitfalls

- **Drifting into the PRD.** The moment a `summary.md` line reads like a requirement — a cap, a
  refusal class, a flow boundary — the skill has been left. Record the underlying decision and let
  `pdd:plan` state the requirement with its `REQ-F` identifier.
- **Checklist drift.** Working down the move library because it is there. Follow the last answer;
  the library only names doors.
- **Two questions in one breath.** "So how will you do it, and when do you start?" is two turns
  compressed into one, and the second half never gets answered.
- **Offering options.** Naming A and B makes the user pick from the agent's imagination. Offer the
  axis instead: "Is the constraint here time, or money?"
- **Filling silence.** A pause after a question is the user thinking. The second question, asked
  before the answer lands, erases the first.
- **Paraphrasing into a claim.** A `summary.md` line the user never said is the failure this skill
  exists to prevent. When in doubt, quote.
- **Jargon creep on the way out.** The summary is where domain words re-enter, because summarising
  feels like it needs them. Apply the same noun test to `summary.md`.
- **Slug as flow name.** A directory name chosen at minute one is not a business flow and must not
  appear in the PRD's section headings without the user having said it.
- **Ending on a plan.** The output is a clarified statement, not a task list. Convert nothing into
  steps unless the user asks for steps in a later turn.

## Verification

- `<plan-dir>/notes/` exists with `qa.md` entries for every exchange in the session, in order, no
  gaps in the numbering.
- No `A` field contains words the user did not say; every `Reading` carries its label.
- No sentence in any record file is a negation without a preceding construction, and none carries
  two unknowns.
- `summary.md` lines each trace to a `[Qn]`.
- `notes/` contains no `REQ-F`, no acceptance criterion and no task — those belong to `pdd:plan` and
  `pdd:decompose`.
- The four closing tests are answered out loud by the user, not assumed.
