---
name: plan
description: "Use when planning a change: writes a behaviour-first PRD."
version: 2.5.1
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, planning, prd, requirements]
    related_skills: [decompose, implement, review, explain]
---

# PRD Planning — business logic and behaviour

A PRD has one purpose: a reader who was not in the conversation must be able to state every
requirement the user gave, exactly as the user meant it. Completeness and precision are the whole
acceptance of the document, because a requirement the document leaves out is a requirement the build
will not have, and a sentence two readers can take two ways is a requirement that does not exist
yet. Shape, brevity and reassurance are secondary virtues, and the PRD drops all three wherever a
virtue costs a reader a fact.

A PRD states what the business does: who acts, what the business guarantees, when the system
refuses, and what must never happen. The PRD is written at the level a business owner can argue
with, because the owner is the reader who can still change the business cheaply.

The template carries the shape of the answer, and this file carries the rules for filling the
template. A finished PRD therefore contains no explanation of what a PRD is and no account of its
own method. A filled placeholder is deleted.

**One rule keeps the document small: a sentence the code already answers does not belong in the
PRD.** Flags, schema keys, file paths, module layouts, endpoint tables, response shapes, error-code
internals, timeout values, buffer sizes and test designs are all readable from the tree, so the PRD
states instead what the tree cannot answer: the business intent, the behaviour, the refusals, the
invariants, the external promises, and the trade-offs nobody recovers from the code. A PRD that
carries the readable facts hands `pdd:decompose` micro-decisions dressed as requirements, and
`pdd:decompose` then cuts the plan into micro-tasks with micro-verification, which is the failure
this document exists to prevent.

**Every requirement is one of two kinds, and the kind decides how the reader accepts the
requirement.**

| Kind | Content | Acceptance object | Prefix |
| --- | --- | --- | --- |
| **Functional requirement** | Adds or changes one observable behaviour | The behaviour becomes falsifiable once modelled (flow, command, refusal, invariant) | `REQ-F-<flow>-<n>` |
| **Architectural requirement — constraint** (`C`) | A structural rule a command can decide: dependency direction, cycles, public surface, a metric budget | The code obeys the rule, decided by a check that returns pass or fail | `REQ-A-C-<n>` |
| **Architectural requirement — judgement** (`J`) | A structural position no predicate decides: where a seam sits, how responsibilities split, whether an abstraction earns its keep | A named ruling — the rule, its scope, the observation that would show it broken — read against the code | `REQ-A-J-<n>` |

Performance work is normally architectural, because only a structural change produces an
order-of-magnitude gain, so acceptance carries two claims: the metric enters its budget, and the
structural rule that produced the improvement holds. A change that needs both a new behaviour and a
new structure splits into one `REQ-F` plus one `REQ-A`, because the two acceptance objects differ
and a merged requirement verifies neither side.

## When to use

- The user names the PDD workflow, PDD planning, or asks to plan a feature, refactor, migration or bug
  batch, or asks for a PRD / requirements document.
- The request is vague enough that implementation would start with guesses about the business.
- A change spans several behaviours, and later agents need one statement of what the business now does.
- The change passes to four skills: `pdd:decompose` cuts the work into four classes of task,
  `pdd:implement` implements one seam, `pdd:review` judges the code, and `pdd:explain` re-tells this
  document to a non-engineer.

## Preconditions

- The request, the repo, existing issues/ADRs/docs and any stated constraints are in hand.
- The output is `<plan-dir>/PRD.md`, built from `assets/PRD.md`, where `<plan-dir>` defaults to
  `.plan/<DD-MM-YYYY>/<slug>/` and follows the repo's convention when the repo has one.
- The document is written in the project's working language. Business nouns (`order`, `settlement`,
  `refund`) stay in the language the operators use, and an identifier enters only where the business
  itself names one (`USDC`, a regulatory form number, a tariff code).
- The author lists the plan dir's siblings before writing (`find .plan -maxdepth 2 -type d`), because an
  earlier plan may already own this territory and the recorded decisions of that plan constrain the new
  one. A PRD that contradicts a live decision without naming the conflict has re-decided the matter
  silently.
- Open questions that arrive from `notes/summary.md` are closed here, by a decision or by asking the
  user, because the PRD carries no open question and a later phase must not meet one.

## Workflow

### 1. Learn the business before the code

The author asks and answers five questions from the user and from documents, never from the tree:

- **who acts** — the actor list, each actor's permissions, and which actor refuses which other actor;
- **what moves** — money, goods, entitlement, state, and which of those movements is irreversible;
- **when the system refuses** — the refusal conditions, and what the refused party sees;
- **what must never happen** — the failures the business calls unacceptable rather than inconvenient;
- **what the numbers are** — rates, caps, windows and deadlines, with the authority that sets each.

A sentence that survives only because the code does it that way is a bug report, not a business
rule.

### 2. Take from the repo only the facts that change a business judgement

The author reads the surfaces the request touches for three facts: an external promise the change
would break, a compatibility burden with real cost, and an existing refusal whose meaning must
survive. `search_files` and `read_file` settle those three facts. Everything else the tree offers —
naming, structure, defaults — the later phases recover, so the PRD leaves naming, structure and
defaults out.

### 3. Clarify in rounds, in business vocabulary

The author asks until the next answer would leave the document unchanged. A question earns a round only
when the user is its only possible answerer, because a question the author can settle is settled. Six
questions meet that test:

- who is allowed, and who is refused in the same situation;
- what the refused party sees, and what the refused party can do next;
- which state change is irreversible, and whether the business intends that irreversibility;
- the caps, windows and deadlines, and who may change each of them;
- what happens to work already in flight when the new rule lands;
- which existing promise this change weakens, and who agreed to that weakening.

The author does not spend a round on stack, schema, flags or file layout, because the tree and
`pdd:decompose` settle those choices. A question about those choices produces a decision nobody
owns. A round ends with a decision the author made or an answer the user gave, and a round never ends
with a question left in the file.

### 4. Write the business model

- **Actors and objects** — each object with its unit, its bounds (money in minor units, quantity,
  timestamp, identifier space) and its reversibility.
- **Decision table** — one row per operation: inputs, precondition, outcome (`apply`, or
  `refuse:<class>` with a class name the business uses), and what must hold afterwards. Refusals stay in
  the table.
- **States** — the legal moves between states, and the moves that must never happen.
- **Invariants** — each invariant with the range over which it holds.
- **Deliberately left out** — the rules the author does not encode, each with its reason. The left-out
  rules land in §9 beside the non-goals, because a rule left out is a non-goal that happens to be a rule.

### 5. Write the behaviour, one section per flow

A flow is what a person does from trigger to outcome, and the flow runs as a sequence of commands
against the state machine. The later phases schedule and verify against the flow, so the flow is
this document's unit too.

Each flow section carries six things: who triggers the flow and when; the normal path, step by step,
in business terms; the refusal path, naming the refused actor and what that actor sees; the edge
behaviour (nothing to act on, the maximum, the same request twice, out of order, malformed input,
interruption halfway) stated as business consequences; the things that must never happen; and where
a business person sees the outcome holding — which screen, report or statement.

The author does not organise this section by endpoint, file or layer. An endpoint table describes an
interface, while a flow describes what the business does, and only the flow survives a refactor.

### 6. Declare the architecture, then separate the two kinds of requirement

The author writes §5's architecture — the target structure and its constraints — before deriving any
`REQ-A`, because an architectural requirement with no target structure is only a wish.

§5 is the one place in the document allowed to describe structure, because for an architectural
requirement the structure is the deliverable. The section carries six facts:

- the module boundaries, and each module's responsibility;
- the allowed dependency directions, and the forbidden dependencies;
- the external surface, naming which symbols other parts may use;
- the layering or partitioning rules, and the cycles those rules forbid;
- for a change that touches performance: the measurement method, the current baseline, the target
  budget, and the structural change that produces the improvement;
- **every shared facility this change adds, test-side facilities included.** When the author writes only
  the generator, each verification task declares its own `sink()` / `fakeTransport()` / config double,
  the existing duplication scanners do not recognise those names (a marker list is a finite
  enumeration), and the duplication ships silently, while one shared facility is the entire value of
  this kind of change. The architecture names each shared component, what the component owns, and the
  check or the reader that answers the rule that spec files must not build their own. A shared
  component left out becomes a new `REQ-A` plus a construction task, and that addition reopens the
  contract.

A functional requirement names three things: the flow the requirement belongs to, the commands the
requirement adds, and the state or refusal class the requirement changes.

The acceptance method decides the kind of requirement, and the size of the change does not. A result
the author can write as "some behaviour of some flow" is a functional requirement; a result the
author can write only as "some code must not do X" or "some metric must land at some value" is an
architectural requirement.

### 7. Derive the requirements from the behaviour

**Functional requirements**: `REQ-F-<flow>-<n>`, one claim each, two lines.

```
#### REQ-F-<flow>-1 <the behaviour in one falsifiable sentence>

- **Failure shape**: <who discovers what is wrong, and when, if this does not hold>
```

A `REQ-F` claim restates a line that already exists in §3 or §4, and the author points at that line
before writing the requirement. A claim with no source line is an invented requirement rather than a
derived one. The claim carries no citation, because the flow prefix in the id already carries the
trace, and a pointer to a numbered row drifts the first time the row moves.

**Architectural requirements**: one claim each, four lines. The fourth line separates an
architectural requirement from a functional requirement, and the line takes one of two forms.

A **constraint** (`REQ-A-C-<n>`) is acceptable only with a check that decides the constraint:

```
#### REQ-A-C-1 <the structural rule in one falsifiable sentence>

- **Scope**: <which modules, packages or symbols the rule quantifies over>
- **Violation appearance**: <what a violation looks like in the tree, concretely>
- **How it is checked**: <the command that returns pass or fail; naming the tool is allowed here, because the check is the acceptance mechanism, not an implementation detail>
```

A **judgement** (`REQ-A-J-<n>`) is acceptable only with the observation that would show the
judgement broken. A reader decides a judgement by walking the code against the rule, and no other
mechanism decides a judgement:

```
#### REQ-A-J-1 <the structural position, in one falsifiable sentence>

- **Scope**: <which modules, packages or symbols the rule quantifies over>
- **Violation appearance**: <what a violation looks like in the tree, concretely>
- **What would show it broken**: <the change or arrangement that would make the rule false, concretely>
```

A claim that a command can decide loses a mechanism when the author writes the claim as a `J`, and a
claim that no command can decide gains only an assertion of the claim's own wording when the author
writes the claim as a `C`.

One claim per requirement, because anything that needs two sentences is two requirements. A
requirement every implementation would satisfy is deleted.

### 8. Record only the decisions the code cannot recover

A `D-n` carries the chosen value and the alternative the value beat (`Rejected: <alternative> — <one
clause>`). §7 exists for external promises, regulatory constraints, compatibility burdens, cost
ceilings and time windows, because whoever reads the code next would re-decide those facts wrongly.
A decision that merely restates the implementation belongs in the commit message.

### 9. List the surfaces the business sees, without their wiring

§8 carries one row per surface (screen, CLI command, report, statement, API a third party
integrates): who uses the surface, what the surface shows, and what an error looks like to that
user. The route string, flag name, payload shape and schema keys are `pdd:decompose`'s business
against the tree, so the PRD leaves those three out.

### 10. Self-check and hand off

The author walks the checklist below, then tells the user where the PRD sits and which decisions the
author defaulted, with the reason each alternative lost. A multi-behaviour or architectural change goes to `pdd:decompose`, and a
single-behaviour change goes to `pdd:implement`.

**The author sweeps the finished draft for the flag names, schema keys and paths the author's own
hand wrote in.** These details arrive by default while the author thinks about the surface, and a
grep removes the details where rereading does not. The sweep patterns are `--[a-z][a-z-]+`,
`[A-Z]{2,}_[A-Z_]+` (env vars), backticked lowercase terms (`message`, `numRuns`), and
`[a-z]+/[a-z*/]+` (paths). Each hit is replaced by the noun the operator would use —
"machine-readable mode" for a flag that selects JSON output — or kept deliberately, and paths
survive only in §5, a `REQ-A`'s scope, a measurement command and §8's error shape, because those
four places describe the deliverable itself.

## Decision rules

### What belongs in the document

- **Business quantities stay; implementation constants go.** A fee rate, a cap, a settlement window and
  a statutory deadline are business facts, and each fact carries its source. A retry count, a buffer
  size, a cache TTL and a timeout in milliseconds are implementation choices, and the PRD discovers
  those choices rather than specifies them.
- **Name the actor, the moment and what the actor sees.** "The system rejects invalid input" is
  unfalsifiable, while "a merchant whose settlement exceeds the daily cap is refused at submission and
  sees the remaining headroom" can be argued with.
- **One reading only.** A sentence a reader must interpret is not a requirement yet. Where two readings
  are possible, the author writes the distinction — which actor, which moment, which case — or asks the
  user and writes the answer into §7. The implementer settles a left-open point silently, and the owner
  never sees the choice.
- **Every requirement the user stated appears once, in the flow it belongs to.** A requirement assembled
  from what the code already does is nobody's requirement, and a requirement the document is too tidy
  to record is the one that goes missing.
- **One flow per section, one claim per requirement.** The count of requirements follows the count of
  business behaviours, not the count of endpoints or database tables.
- **Write the refusal as a first-class outcome.** A refusal names the actor refused, the condition that
  refuses the actor, the refusal class, and what the actor can do next; a refusal that appears only as
  an error code in the code is undesigned.
- **State an invariant with its domain.** "No balance goes negative" fails as written the moment a fee
  correction exists, while "no balance goes negative, in settlement or in withdrawal" survives review.
- **Record the trade-off, not the preference.** A decision names what the decision cost, and a record
  with no cost is a description.

### Deciding and asking

- **The author decides every question that one option wins.** When one option is cheaper, safer or
  consistent with a decision the document already records, the author takes that option and records it
  as a defaulted decision with the reason the alternative lost.
- **The author asks the user only when no option wins.** When two options split on a trade-off the
  business owns — who is refused, what is irreversible, which cap, which window — the author asks and
  waits, because the answer is a business decision and a guess becomes a requirement nobody agreed to.
- **A PRD carries no open question.** A document handed off with an unanswered question is not finished:
  the implementer answers the question by accident, silently, and nobody records the answer.

### The two kinds of requirement

- **The acceptance method decides the kind, not the size of the change.** A one-line structural fix is
  still an architectural requirement, and a new refusal class is still a functional requirement.
- **A functional requirement may not argue "the architecture would be better", and an architectural
  requirement may not accept "behaviour unchanged".** Behaviour unchanged is an equivalence check (a
  refactoring guard) rather than an acceptance criterion, and a requirement that mixes the two can be
  neither falsified nor rejected.
- **An architectural requirement must be decidable — by a command or by a ruling.** A `C` carries the
  rule, the scope, the violation appearance and the check, and a `C` missing any one of the four is an
  opinion. A `J` carries the rule, the scope, the violation appearance and the observation that would
  show the judgement broken, and the absence of a check is not a defect in a `J`, because a script that
  asserts a judgement certifies rather than tests.
- **A performance requirement needs all three parts**: the measurement method and baseline, the target
  budget, and the structural change that produces the gain. A requirement that says only "faster" can be
  neither accepted nor rejected, and the baseline is taken with the same instrument and the same
  command, as a median.
- **A change that needs both a new behaviour and a new structure** splits into one `REQ-F` plus one
  `REQ-A`, because acceptance written as one requirement degrades to "both are done, so we are finished".
- **The author measures the rule in the tree before writing a `REQ-A`.** The architectural check is one
  of decompose's guard-gate conditions ("all green before the change"), so a rule already violated
  today — duplicated logic over four files, dozens of zero-reference exports, a duration past its
  budget — written as "must be zero" forces decompose to pretend the gate is green or stop. The
  measurement decides the form of the check: a compliant rule takes an absolute form (zero hits), and a
  violated rule takes a **relative baseline** that freezes today's named violations and forbids the list
  to grow, or requires zero after the change, with the plan stating which half is in scope. The author
  measures the rule's **boundary** at the same time, because "no module may build its own X" often
  catches a legal second layer such as a field value-domain model, so the author reads the hits before
  fixing the scan domain.

### Measured values

- **A number the business commits to is measured before the author writes it down.** Rates, caps and
  windows come from the user, a contract or a regulation, and the authority sits beside the figure.
- **A number that describes current performance is measured, not estimated.** The author reads the built
  artifact, runs the exporter, and times the query with the command that produced the number, then
  publishes the median of three runs. A speed claim stated as a ratio against a measured
  baseline survives shared load, and an absolute duration does not, because an absolute duration encodes
  worker count and contention.
- **The author traces a value to the form the business actually receives.** The layer that persists a
  value routinely re-prefixes, rounds or hashes what the caller assigned, so a rule written against the
  assigned string describes something nobody sees.
- **The author enumerates the family before writing a rule that spans N members.** Two list surfaces
  served by different modules may return different envelopes, so the author reads each surface's actual
  shape and writes the rule against the families that exist.
- **The author diffs every table of names against the tree with code.** The §5 module list and the §8
  surface list are sets a command can compare, a long table read by eye hides one wrong row, and the
  implementer inherits that row as a decision.
- **A scan-based count carries its method.** "27 zero-reference exports" and "35" can describe the same
  tree, because the first counts a mention inside a comment and the second strips comments, so the
  author writes the exclusion rules beside the number (comments stripped, string literals, type-only
  exports, file extensions). Without the exclusion rules, a stricter scan that contradicts the number leaves
  nobody able to tell method drift from a real change, and a written baseline turns "which number is
  authoritative" into a rule others must obey. An executable check is authoritative where one exists,
  and a quick grep only sizes the work.
- **The author gives a behavioural-equivalence rule a negative control** by naming the change that must
  make the result visibly wrong, because a rule with no control passes forever.
- **The author probes the behaviour a requirement will assert before writing the requirement.** The
  author reads the seam, then runs the seam once with the hostile input. A requirement written against
  an inferred behaviour fails on day one or states a promise the code never made, while a one-line probe
  settles in seconds what a paragraph of inference gets wrong. The observed output belongs in the
  requirement's failure shape, and the probe is how a plan discovers that a change called a test rewrite
  carries one new behaviour.

### Consistency

- **The author tests the conjunction after every round**, comparing each new answer against every
  recorded decision and existing ADR, because individually reasonable answers routinely contradict each
  other — a mandate to act whose only authorised actor another answer excludes. When two answers
  collide, the author writes the reconciliation as a `D-n` carrying the boundary ("this one behaviour
  changes; every other finding stays pinned to today's behaviour and is filed as its own issue"), so the
  implementer cannot read the plan as licence for either extreme.
- **The author gives a state-specific behaviour the hook the behaviour needs, or records the
  reduction.** "The lockout notice is a warning" has only violations as honest options if every error
  renders through one element with no variant, so the author names the hook here or writes the scope
  reduction down.
- **The author verifies with `search_files` over the call sites a claim that the existing path already
  does the thing**, because an ADR mandating one write path describes intent and implementations bypass
  the ADR with an inline copy.
- **The author writes a parity rule as two enumerated sets.** "Everything a merchant can do, an agent
  can do too" is prose until both sides are sets with a fixed allowlist — see
  `references/parity-requirements.md`.

### Document hygiene

- **Every requirement maps onto something the document already declares** — a flow in §4, a rule in §3
  or §5, or a §9 non-goal. A requirement that maps to nothing is scope nobody agreed to, and a flow with
  no requirement is behaviour nobody will be held to.
- **The prose stays out.** Current-state essays, history and exploration stay in the repo, and the PRD
  states what the business will do. A paragraph that would read the same after a different
  implementation is describing something other than the requirement.
- **One id space holds for the life of the plan.** A requirement keeps its id from the first draft to
  the last task.

## Pitfalls

- **The PRD is a spec of the implementation.** Flags, schema keys, endpoint tables, file paths, timeouts
  and test plans make the document long and make `pdd:decompose` micro-manage, because decompose
  inherits each constant as a requirement and splits along that grain. A sentence earns its place only
  if the sentence outlives deletion of the codebase.
- **One section per endpoint.** An endpoint list is an interface inventory that says nothing about what
  goes wrong for the actor, and the inventory changes shape every time the transport changes.
- **Boundary cases as a checklist.** `empty / max / duplicate / out-of-order / malformed` filled
  mechanically produces rows nobody reasons about, so the author writes only the boundaries that change
  the business outcome, in business words.
- **Unfalsifiable vocabulary.** "Correctly", "properly", "robust", "supports" and "as expected" hide the
  predicate the reader must be able to attack.
- **A requirement per table or per file.** That cut is a diff partition, and the count of requirements
  follows behaviours.
- **The refusal left implicit.** Every refusal names its actor, its condition and its class, because an
  unnamed refusal leaves a hole where a user meets the design.
- **An item another requirement depends on, left optional.** Omitting the dependency fails the dependent
  requirement, and adding the dependency breaks the optionality, so the author makes the dependency
  required or states the fallback.
- **Two businesses in one PRD.** Different actors, different refusal rules and different readers mean
  two documents, because one document's sections contradict each other by paragraph forty.
- **Every item carrying an observation API.** That shape is the withdrawn test contract speaking.
  Observation is derived when the flow is modelled, after the code exists.
- **An architectural requirement written as a behavioural test.** "Behaviour unchanged after the
  refactor" is a guard rather than an acceptance. An architectural requirement is accepted when the code
  obeys the architecture — dependency directions, boundaries, surface, budget — and a `C` is answered by
  its check while a `J` is answered by a walk that names the code it read.
- **A performance requirement with no baseline and no structure.** With no baseline there is no before,
  and with no structure nothing can be attributed to the after, so what is left is "some optimisation
  was done".
- **A refactor with no declared target.** With the target structure unwritten, the refactor has no
  termination condition and nothing to check.
- **A test-infrastructure change that names only the generator.** §5 names "the arbitrary-string module"
  but not "the test bench the spec files share", so each verification task writes its own seam by
  responsibility, and the repo's existing duplication scanners do not recognise those names (a marker is
  a finite enumeration). The author derives the shared-facility list from "what every spec file will
  use" rather than from "what modules I am adding", because the generator, the test bench, the fixture
  factory and the shared scratch directory all sit on the same table.

## Verification

- [ ] every flow has a trigger, a normal path, a refusal path with class and what the actor sees, edge
      behaviour in business terms, what must never happen, and where the outcome is visible;
- [ ] every requirement carries its kind: `REQ-F` traces to a decision-table row or state transition, or
      `REQ-A` carries rule, scope, violation appearance and check;
- [ ] every functional requirement names the flow whose behaviour it changes;
- [ ] every architectural requirement is decidable — a `C` by its check, a `J` by the observation that
      would show it broken — and none rests on "behaviour unchanged" as its acceptance;
- [ ] every performance requirement carries a baseline measured with a named instrument, a budget, and the
      structural change that produces the difference;
- [ ] the architecture section exists whenever any `REQ-A` exists, and every `REQ-A` traces to a rule in it;
- [ ] the document carries no flag name, schema key, file path, module layout, endpoint table, timeout
      or test design;
- [ ] every number carries its authority or its measurement, with unit and source;
- [ ] every `D-n` names the alternative it beat and the cost it accepted;
- [ ] every invariant states its domain, and every exception takes a form that domain permits;
- [ ] the requirements and the decisions form one consistent conjunction when read together;
- [ ] every requirement the user gave appears once, in the flow it belongs to, and is carried by a `REQ`
      that says the same thing as the flow — nothing stated is missing, nothing is invented;
- [ ] every load-bearing noun is defined in §2 or marked a primitive the topic takes for granted;
- [ ] no sentence admits two readings, and no point is left for the implementer to settle silently;
- [ ] no open question remains: every decision one option wins is recorded in §7 or §10 with the reason
      the alternative lost, and every question with no clear winner was put to the user and answered;
- [ ] the document carries no explanation of itself, no history of the conversation and no process state;
- [ ] a business owner could read each flow and disagree with something specific;
- [ ] the document names its source and date, and names the next skill (`pdd:decompose` or
      `pdd:implement`).

> Cross-skill references name the sibling skill and the file separately:
> `skill_view("pdd:decompose", "references/task-construction.md")`. Every sibling is registered under
> this plugin's namespace, so the skill argument always carries the `pdd:` prefix and the path is
> relative to that skill's own directory.

## References

- `de-ai-writing` carries the prose rules for the body: every paragraph opens with its claim, every
  reference names its noun, and every negation anchors a state a reader could meet.
- `assets/PRD.md` is the template: the shape of the answer and nothing more. Every placeholder is a
  prompt to replace and delete, a section the change does not touch is dropped, and the rules for what
  goes in the template stay in this file.
- `references/parity-requirements.md` explains how to write "any operation available in A must be
  available in B" as a falsifiable set relation, including how to enumerate the authoritative side by
  booting the app, where grepping route files misses decorated prefixes and placeholder routes.
- No document-verification script exists, and none is added. A linter can check that every id has a
  field, and a linter cannot check that the sentence describes a business behaviour, while presence is
  the dimension an author optimises once presence is scored. The checklist above is the handoff gate.
