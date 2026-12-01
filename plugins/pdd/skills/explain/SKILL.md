---
name: explain
description: "Use when a plan must be explained to a non-engineer."
version: 2.0.1
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, communication, explanation, metaphor, prd]
    related_skills: [plan, decompose, implement, review]
---

# Explain — the plan, in the reader's world

A non-engineer cannot read a PRD, and a summary written in the plan's own words only moves the jargon
around. This skill explains the plan through one metaphor taken from the reader's own world, and answers
three questions in this order: **what we are going to do, why we are doing it, how we are doing it**. The
explanation has worked when the reader can tell someone else what the plan does without looking at the
document again.

The explanation is also a test of the plan. A plan that resists plain explanation usually rests on an
assumption nobody stated, and the place where the metaphor breaks is where the plan is thin.

## When to use

- The user asks what a plan or PRD does, or asks for a version a client, owner, partner or investor can
  read.
- The owner approves or challenges a plan before implementation money is spent.
- Someone who will never open the repo needs to know what changes.

## When not to use

- The reader is the engineer who implements the plan: hand over the PRD and the task list instead.
- The question is whether the plan is good: that is `pdd:review`'s verdict, and this skill leaves the
  verdict to the reader.
- No plan exists yet: `pdd:plan` writes the plan first.

## Preconditions

- The main agent reads `<plan-dir>/PRD.md`, `<plan-dir>/TASKS.md` and every `<plan-dir>/tasks/T<NN>-*.md`
  in full, because an explanation written from a summary drops a promise without saying so.
- The output is `<plan-dir>/EXPLAIN.md`, built from `assets/EXPLAIN.md`.
- The explanation is written in the reader's language. Identifiers (`REQ-…`, `D1`, `T1`) and file names
  stay as labels; technical vocabulary in prose is banned — `references/plain-language.md` carries the
  banlist.
- The plan is read-only. A contradiction found while explaining goes into the explanation and into the
  reply, and the plan keeps its text.

## Workflow

1. **Choose one metaphor domain for the whole document.** The domain belongs to the reader's week (customs,
   a bank counter, a warehouse, a kitchen, a post office, property management); the domain has a gate, a
   pass, a ledger, a refusal and a rule from above; and the domain is not software wearing a costume (a
   filing cabinet, "the cloud", a data pipeline). Write the domain down with **where it stops working** before the first
   metaphor sentence.
2. **Map the roles before writing prose.** Every actor, stored thing, permission and record gets one row:
   role in the metaphor, the thing in the plan, its id. An entity with no honest role stays in plain prose,
   and an invented role becomes a false claim the reader will believe.
3. **Write the three sections in order.** §1 what changes in the reader's world; §2 the cost of today, the
   outcome, and each real decision with what it gave up; §3 the pieces, who does what, what must finish
   before what, and what will be checked. Each section is prose, and the mapping table sits under the
   picture. A list of ids is not an explanation.
4. **Pressure-test the metaphor.** Reverse a step, run the process at empty and at full, do the same thing twice,
   stop the process halfway, and name what the chosen path costs in the metaphor. A passage that fails is rewritten
   in the metaphor or in plain prose, and the limit is recorded under "where the picture stops".
5. **Deliver.** Write `EXPLAIN.md`, walk the checklist, then reply with the one-paragraph version, the
   decisions the owner must make, and the file.

## Rules

### Say the plan, not the implementation

- **Every promise in the plan appears in the explanation, grouped by area rather than by requirement id**,
  because a missing promise is a defect the reader cannot detect and a boring paragraph is one the reader
  can skip.
- **A check is described as planned until the check has run.** A flow with no model yet is marked as not
  yet verified, because an owner who trusts a check that never ran has approved more than the plan
  delivered.
- **A refusal stays a refusal.** Say who is refused, under what condition, and what they see, because a
  refusal the reader cannot picture is a refusal the reader cannot veto.

### Language

- **A word is jargon when an intelligent reader from outside software would have to ask about it.** The
  test is the reader, and renaming a term in plainer words still leaves a term.
- **Numbers keep their unit and their source**, because "fast" cannot be argued with and "the second page
  loads in under a second" can.
- **A quoted original appears once**, in backticks, followed immediately by its plain meaning, because the
  reader will meet that string on a screen and hiding it sets a trap.

### Honesty

- **A reason the plan never gave is marked "(inference)".** The explanation carries the plan's reasons,
  and the assistant's reasons are labelled as the assistant's.
- **No verdict.** What is required, what it costs, and when the choice would be wrong are explanation; a
  recommendation is given separately and labelled.
- **An unexplainable requirement is a plan gap, not a writing problem.** The requirement goes into the last
  section, "what this explanation does not answer", never under a fluent paragraph that invents a
  mechanism.

## Pitfalls

| Symptom | Cause | Fix |
| --- | --- | --- |
| The reader says "roughly got it" but cannot restate one promise | the section is all metaphor and no outcome | state the outcome and where a bystander sees it |
| The metaphor grows and the plan shrinks | the metaphor became the subject | cut every metaphor sentence that translates back to nothing |
| Two domains in one paragraph | no domain was chosen up front | one domain per document, decided in step 1 |
| The explanation reads more complete than the plan | reasons nobody wrote were supplied | mark "(inference)" or delete |
| A promise the owner never saw | the explanation followed the ids instead of the areas | walk the PRD area by area against §1 and §3 |
| Every decision looks obviously right | only benefits were listed | add what the chosen road costs |

## Verification

- [ ] `EXPLAIN.md` covers every area of the plan, and every promise the owner is being asked to approve
      appears in §1 or §3;
- [ ] one metaphor domain serves the whole document, and the picture states where the domain stops;
- [ ] the role table maps every actor, stored thing, permission and record, with the unmapped ones explained
      in plain prose;
- [ ] the body carries no banlisted term, and every quoted original carries its plain gloss;
- [ ] every inference is marked, every decision carries its cost, and no flow is described as verified
      before its model exists;
- [ ] the reply carries the one-paragraph version, the decisions the owner must make, and the file.

## References

- `assets/EXPLAIN.md` — the document template: the metaphor, then what, why and how.
- `references/plain-language.md` — the jargon test, the banlist with substitutions, the metaphor tests.
- No document-verification script exists, and none is added, because a script can see a missing heading but
  not a sentence that explains nothing.
