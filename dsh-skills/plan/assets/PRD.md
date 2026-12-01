# PRD — <slug>

| Field | Value |
| --- | --- |
| Plan | `<slug>` — <the change in one line> |
| Date | <YYYY-MM-DD> |
| Owner | <who owns the business rule, and can settle a disputed reading> |
| Source | <issue / conversation of date / regulation / contract> |

## 1. Outcome

<What must be true for the business once this lands, and for whom. One or two sentences. Write it
only where the outcome decides scope; a fact that leaves every requirement unchanged is deleted.>

## 2. Actors, terms and objects

| Actor | Who it is | What it may do | What it is refused |
| --- | --- | --- | --- |
| <actor> | <the person or system> | <allowed operations> | <the refusals that apply to it> |

- **Terms**: <term — the meaning the operators use — who set it>. Every noun a requirement turns on
  is defined here or marked a primitive the topic takes for granted.
- **Objects and quantities**: <noun — unit, bounds, whether it is reversible>

## 3. Business rules

| Operation | Precondition | Result | Must hold afterwards |
| --- | --- | --- | --- |
| <operation> | <who may invoke it, in which state> | `apply` / `refuse:<class>` | <postcondition> |

- **States and transitions**: <state — legal moves — moves that must never happen>
- **Invariants**: <the law that holds in every state, with the range it quantifies over>

## 4. Behaviour

### F1 <flow, in the operators' words>

- **Who, and when it triggers**: <actor and the moment>
- **Happy path**: <trigger → each step → outcome, in business terms>
- **Refusal path**: <who is refused, under which condition, which class, what they see, what they can do next>
- **Boundary behaviour**: <only the boundaries that change the business outcome>
- **Must never happen**: <the outcomes that are unacceptable rather than inconvenient>
- **Where it is visible**: <the screen, report or statement where a business person sees it holding>

## 5. Architecture (only when there is an architectural requirement)

- **Module boundaries and responsibilities**: <module — what it owns — what it must not reach into>
- **Dependency direction**: <A may depend on B; A must not depend on C>
- **Public surface**: <the symbols other parts may use; everything else is internal>
- **Layers / partitions and cycles**: <layers, allowed edges, cycles forbidden>
- **Performance (if involved)**: <what is measured, with which instrument; current baseline; target budget; which
  structural change produces the difference>
- **Structure left alone this time**: <structure deliberately left alone, with the reason>

## 6. Requirements

### 6.1 Functional requirements

#### REQ-F-<flow>-1 <the behaviour in one falsifiable sentence>

- **Failure shape**: <who discovers what is wrong, and when, if this does not hold>

#### REQ-F-<flow>-2 <…>

- **Failure shape**: …

### 6.2 Architectural requirements

#### REQ-A-C-1 <the structural rule in one falsifiable sentence>

- **Scope**: <which modules, packages or symbols the rule quantifies over>
- **Violation appearance**: <what a violation looks like in the tree, concretely>
- **How it is checked**: <the command that returns pass or fail; naming the tool is allowed here>

#### REQ-A-J-1 <the structural position, in one falsifiable sentence>

- **Scope**: …
- **Violation appearance**: …
- **What would show it broken**: …

## 7. Decisions

- **D1 <topic>**: <the chosen value>. Rejected: <alternative> — <why, one clause>.

## 8. External interface

| Surface | Who uses it | What they see | What they see on error |
| --- | --- | --- | --- |
| <screen / CLI command / report / statement / third-party API> | <actor> | <what it shows> | <what an error looks like to them> |

## 9. Not in this change

- **N1** <adjacent thing this change deliberately leaves alone — the reason>
- **N2** <a rule deliberately left unencoded — the reason>

## 10. Handover

- Defaulted decisions: <each, marked `defaulted — vetoable until work starts`, with the reason the
  alternative lost; or `none`>
- Next: `<pdd-decompose>` when there is more than one flow or any `REQ-A`; `<pdd-implement>` when there
  is one flow and no `REQ-A`
