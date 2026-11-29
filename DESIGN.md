# PDD 3.0 — Design Philosophy

**An automated code-production process whose binding constraint is evidence, not throughput**

---

## 1. The asymmetry that motivates the design

Two costs move in opposite directions.

**The cost of producing a change has collapsed.** Agent frameworks write code at a rate that is now limited by dispatch breadth rather than by human typing speed; a second attempt at a failed edit costs tokens, not days; five parallel worktrees are a routine configuration. Whatever the absolute number, the direction is unambiguous: production throughput per engineer-hour has risen by a large factor and continues to rise.

**The cost of verifying a change has not collapsed.** It is bounded by three things that no amount of generation speed touches:

| Component | Why it resists automation |
| --- | --- |
| The oracle | Someone must state what "correct" means in a form a machine can decide. That statement is design work, not inference. |
| The acceptance act | A human must accept that the evidence implies the claim. Reading a diff and a log is not compressible by generating more code. |
| Systems without an oracle | Where behaviour is not mechanised — naming, layering intent, migration risk — review bandwidth is the only instrument, and it is human-bound. |

Three consequences follow, and they determine the whole design.

1. **Throughput is not the binding constraint; evidence is.** A pipeline optimised for production rate increases the volume of *unverified* change, and defects pushed downstream cost more than defects caught in place.
2. **Production must therefore be constrained to what verification can absorb.** A task that cannot be accepted by a decision procedure is not ready to be dispatched, regardless of how easy it is to implement.
3. **Verification is the design object.** The architecture of the process is the architecture of its acceptance criteria; everything else — task splitting, DAG order, dispatch parallelism — is downstream of that.

This is the premise the rest of the document reasons from: *code has become cheap to write and remains expensive to trust.*

---

## 2. The thesis: enumerate to a declared strength, then refuse to claim more

We do not aim to prove programs correct. We aim to make every claim **refutable in a bounded number of steps, with a reproducible witness**.

A claim qualifies for the process only if it satisfies three conditions:

| Condition | Meaning | Failure mode it excludes |
| --- | --- | --- |
| **Decidable** | A command returns pass or fail; no judgement call at the moment of acceptance. | "Looks right", "seems reasonable", reviewer mood as an oracle. |
| **Bounded** | The space is finite, and completeness is claimed only up to a declared interaction strength `k`. | "Tested thoroughly"; a completeness claim with no strength attached to it. |
| **Attributable** | A failure names the cause — a seed, a minimal sequence, a rule, a file. | "Something broke"; failures that survive as anecdotes rather than as evidence. |

A decision table is the instrument, not the objective. It converts an unbounded question (*does this work?*) into a finite one (*does the implementation agree with every combination of the variables this decision depends on?*). What remains after that conversion is smaller than anyone expects: if no conjunct in a rule has more than `k` literals, then `k`-way combinations reach every combination the decision can distinguish, so the space is not sampled — it is enumerated. The result is not a proof of correctness, but it is stronger than a test suite: **a green run states the strength it was exhaustive to, and a red one hands back the literal assignment that broke it.**

What enumeration does not supply is completeness beyond `k`, and the design says so rather than rounding it up. A green array means *no defect outside a term of `k` literals* — never *the code is correct*. The design absorbs the limitation in three ways:

- a green claim never carries more weight than its `k`, which is written into the report beside it rather than assumed;
- where behaviour cannot discriminate between correct and incorrect designs (structure, dependency direction, layering), acceptance moves to a **structural check** instead of a behavioural test (§4);
- where neither can decide, the process says so and routes the judgement to review, rather than manufacturing a test that would only appear to decide.

---

## 3. Acceptance is typed, so requirements are typed

The acceptance method decides the kind of requirement — not its size, not its urgency.

| Kind | Content | Acceptance object | Identifier |
| --- | --- | --- | --- |
| **Functional** | Adds or changes one observable behaviour | The behaviour becomes decidable once its decision table exists: rows, refusal classes, class partitions, `k` | `REQ-F-<flow>-<n>` |
| **Architectural — constraint** | The code obeys a rule a command can decide: boundaries, dependency directions, surface, a performance budget | The code obeys the rule, decided by an executable check — not by a behavioural test | `REQ-A-C-<n>` |
| **Architectural — judgement** | The code matches a structural position no predicate decides: where a seam sits, how responsibilities split, whether an abstraction earns its keep | A named ruling — rule, scope, the observation that would make it false — read against the code | `REQ-A-J-<n>` |

The distinction between behavioural and architectural exists because the two were previously conflated, and
the conflation produced two symmetrical failures. The split inside the architectural kind exists for the
same reason one level down: a rule no command can decide was being written as a check, and the check — which
asserts the clause's wording, not its truth — certified the architecture instead of testing it.

- **Architecture written as behaviour.** "Behaviour unchanged after the refactor" is a *guard*, not an acceptance criterion. A migration accepted on that basis has no termination condition and nothing it can refuse; any structure passes.
- **Behaviour written as architecture.** A feature whose only evidence is "the layers are respected" ships unverified behaviour behind a green structural report.

Performance belongs to the architectural kind for a specific reason: order-of-magnitude gains come from structure, so acceptance requires both *the metric enters its budget* and *the structural change that produced it holds*. A requirement that says only "faster" can be neither accepted nor rejected.

---

## 4. Four classes of task, classified by acceptance object

Tasks are not classified by motive ("this is a cleanup", "this is a new feature") but by **what it is that has to be accepted**.

| Class | What changes | Acceptance object | Evidence required |
| --- | --- | --- | --- |
| **Construction** | A behaviour that did not exist | The new behaviour is usable from the real entry point | The entry point triggered; the affected suites and the typecheck still green |
| **Verification** | Nothing in production; a model, a baseline or a check | Behaviour becomes exhaustively covered to `k` (A), preserved (B) or structurally constrained (C) | Both arrays with `k` recomputable; bit-identical rerun; a mutated table that reddens the suite |
| **Migration** | Production code, tests and docs move; behaviour does not | Equivalence under an oracle, with a retention list | Oracle output, source→target set comparison, old path removed |
| **Removal** | Something ceases to exist | Non-existence, proven | Zero references, compile passes, no node left in the dependency graph, tests that die with it deleted |

**One task carries exactly one class.** A mixture — moving files while changing behaviour, deleting code while adding tests — splits into two, because the acceptance objects conflict: behaviour, equivalence, structure, non-existence. Written as one task, failure cannot be attributed, and the acceptance step silently degrades to "both halves were touched, so it is done".

There are exactly four classes because there are exactly four kinds of acceptance object. That is the whole derivation, and it is why the classification is stable: adding a fifth kind of task would require inventing a fifth kind of thing that can be accepted, and the process would have to define its oracle first.

What the classification buys:

1. **Attribution.** A failure names the class that owns it, and therefore the artifact to inspect.
2. **Parallel safety.** Different classes touch disjoint artifact kinds — production, model, structure, references — so parallel dispatch does not contend for the same acceptance surface.
3. **Honest accounting.** Refactors and deletions stop being disguised as construction. In the previous design every task became construction, and the two hardest kinds of change (preserve behaviour, prove absence) were never accepted at all.

---

## 5. Verification methodology

### 5.1 The unit of testing is a decision table; the flow owns it

A **flow** is what a person does from trigger to outcome: a command set acting on a state machine, governed by invariants. It is the unit the plan describes, the unit decomposition schedules, and the unit one verification task owns. Inside it, the unit of testing is the **decision table** of each operation — because that is the smallest object whose combinations can be enumerated.

The reason is arithmetic rather than taste. When the unit of verification was the task, the number of tests was a function of the number of tasks, and the number of tasks is set by scheduling constraints — parallelism, attribution, review scope. That is a formula for unbounded growth: every improvement in dispatch efficiency produced more tests. With the flow as the unit, the count is:

> *(terms across the flow's tables) + (covering-array rows: v^k · log n)*

which is bounded by the size of the business surface — its rule count and its value classes — not by the size of the schedule. The first term is linear in the rules; the second grows with the logarithm of the variable count and with the strength `k`, which is why a wide table is split rather than weakened.

### 5.2 Three shapes of verification, each with its own logic

| Shape | Question | Used when | Evidence |
| --- | --- | --- | --- |
| **A — decision-table coverage** | Does the new behaviour agree with its table for every combination the decision depends on? | After construction is accepted | PTEST (one row per term, the other terms negated), NTEST (strength-`k` array under the negation constraint), `k`, the class partition, and the mutated-table control |
| **B — behavioural guard** | Is behaviour preserved exactly? | Before and after a migration | Baseline frozen *before* the change; the same command rerun bit-identical |
| **C — architecture check** | Does the code obey the structural rule? | For every `REQ-A-C` | Green before, green after, and **one injected violation must turn it red** |

Shape C carries the epistemic weight that behavioural testing cannot: where a rule prohibits a shape rather than producing an output, no behavioural test can see it. The check is only accepted together with a demonstrated failure mode — a check that cannot go red is not a check.

Shape C has a boundary, and the boundary is what decides `C` from `J`. A check can enumerate imports, count
cycles, compare a public surface to a declared set, read a duration against a budget. It cannot decide
whether a seam is in the place a maintainer would put it, or whether an abstraction repays its cost. Writing
a script for the second kind produces a file that restates the clause and goes green forever, so a `J` is
accepted by a reader who names the code walked and the arrangement that would have made the rule false, and
the absence of a check is not held against it.

### 5.3 Two gates encode the direction of dependence

- **Model gate.** A-class verification is dispatched only after every construction task it covers has been accepted. A model of code that is still in flight describes a fiction.
- **Guard gate.** Before a migration or removal: the B-class baseline has run and is frozen read-only, and the C-class check exists and is all green. After the change both rerun with the same command.

The gates are not process decoration; they are the operational form of two facts about evidence — *you cannot model what does not exist*, and *you cannot prove equivalence without a before*.

### 5.4 Negative controls are obligations, not advice

Four rules carry most of the regime's reliability:

- **Every check must have a demonstrated failure mode.** The worker executes this: perturb one byte at an exactly-once anchor, run the check, restore, rerun. Red under the perturbation, green after restoration, byte-identical — or the check cannot see that error.
- **Count > 0.** Green without executed volume is unfinished work. Selecting zero cases and exiting zero is not a pass.
- **A red that moves is a changed expectation, not a rerun.** The arrays are generated from the table, so a run is deterministic: the same rows, the same outcomes. If a failure stops reproducing without a diff, either the table changed or the implementation was edited — and re-running until green is how the second one hides.
- **Completeness is auditable at review time.** Under sampling, "is this enough?" was an opinion; here it is an arithmetic check — recompute `k`, reconcile rows against terms, walk the `(operation × state)` matrix. A reviewer who cannot do that has been handed a claim, not evidence.
- **The cut is audited by readers who did not write it.** A wrong scope or an undecidable acceptance criterion is invisible to the author of the cut, because the cut was made from the same understanding that produced the error, and it is expensive to the reader, because the mistake surfaces only after the work behind the task is sunk. Read-only auditors therefore read the finished cut — one per seam boundary, with both sides in front of the same reader — and their findings are reproduced by the main agent before any of them is adopted.

### 5.5 What is deliberately absent

| Removed | Reason |
| --- | --- |
| A proposition per task, with a proof pair | Ties evidence volume to schedule size; produces tests ≥ tasks |
| Property-based sampling of a decision table | The discrete space is enumerable; sampling it trades a bounded, auditable claim for a statistical one, and pays generator and shrink maintenance for the privilege |
| A designated test site per task | Makes the test an artefact of the task rather than of the flow |
| Mutation testing as a per-commit gate | Cost scales with code, benefit does not; kept as a targeted control |
| Document linters | They score presence. Once presence is scored, the author optimises only the checkable half and ships a well-formed empty plan |
| Numeric task quotas (`≤ 2 files`, `≤ 5 steps`) | Played up to as targets; a split produced that way costs more than a coarse one |
| A final gate certifying the whole run | Invites "do it first, check later"; attribution belongs at the layer boundary |
| A universal architecture check | A rule no predicate decides was forced into an executable check, so the check lagged the architecture and every relaxation of it needed an amendment. `REQ-A` now splits by what decides it: `C` by a command, `J` by a read |
| Numeric group sizes (`≤3 tasks`, `ceil(n/3)`, `≤3 plans`) | A count is not a boundary. A review unit follows a flow or a module; the cut audit follows the seams; an archive batch follows a supersession chain. The numbers were played up to and read nothing |
| Recorded hashes of contract files | The plan directory's own diff answers the same question with one command and leaves no bookkeeping behind |
| Arrays committed beside the model | A committed array is a second copy of the table. The harness generates it and the model stays the only artefact |

---

## 6. Division of labour, and the invariant that protects it

| Role | Owns | Explicitly does not |
| --- | --- | --- |
| **plan** | The claim: business model, one behaviour section per flow, `REQ-F` / `REQ-A` | Describe anything recoverable from the code (flags, paths, schemas, test design) |
| **decompose** | Order, boundaries, classes, gates, DAG | Write tests, models or production code |
| **implement** | Execution in the given order, acceptance by class; with no tasks, the cut and dispatch of one flow's slices (no contract persisted) | Re-plan, re-cut a dispatched task, edit the contract, write tests or models, persist a breakdown |
| **review** | Independent judgement; two reviewer types selected by class | Modify code; repairs are new tasks |
| **explain** | Faithful restatement for a non-engineer | Introduce claims the plan does not contain |

The invariant underneath: **no role may silently rewrite another role's artifact.** In an agent pipeline the cheapest failure is upstream text edited until downstream passes — a relaxed clause, a widened baseline, a task re-cut to match what was built. The moment that is possible, attribution dies, and with it every measurement the process depends on. Hence dated amendments instead of in-place edits, `delta ⊆ owned`, and a stored hash of the task file compared at acceptance.

---

## 7. What the process buys

- **Cost per accepted change is linear in flows touched, not in tasks dispatched.** Verification no longer grows with the schedule.
- **Refactors and deletions become first class**: an oracle bought before the move, a retention list, an absence proof. Previously these were the two changes the process could not accept at all.
- **Parallelism is safe**: acceptance is per class and per owned file set, so concurrent work in one layer cannot corrupt another's verdict.
- **Evidence is reproducible**: command, raw output, seed, hash — a reviewer can rerun rather than trust.
- **Failures are routed, not absorbed**: a verification agent that finds a defect reports the trace; the defect becomes a construction or migration task; the gate closes again on the affected flows.

---

## 8. What it costs

| Cost | Nature |
| --- | --- |
| Table transcription | The decision table must be written before it can be trusted, and every value class declared; that is real design work the production side does not perform |
| Table drift | The transcribed table is a second copy of the rules and rots silently; the only detector is the mutated-table control, so a table nobody mutates is a table nobody has checked |
| Cross-flow integration | No single flow's tables cover interactions between flows; review carries that load |
| Discipline is load-bearing | Drop the class table or a gate and the system degrades quietly into "tests as artefacts" — the previous failure, reintroduced without a symptom |

---

## 9. Open problems

1. **Cross-flow and emergent behaviour.** Flow-level modelling bounds cost precisely because it does not model composition. Integration defects between flows are found by review and by production, not by the oracle.
2. **Subjective properties.** Naming, layering intent, and whether a seam is in the right place remain review-only — as a class (`REQ-A-J`), not as a residue. Two reviewer types narrow the variance; they do not mechanise it, and a script written for a `J` would certify the clause rather than test it.
3. **`k` and class calibration.** The class partition is a modelling judgement, and a partition with one class per variable is a sample wearing a table's name. No rule yet decides how finely a numeric domain must be cut.
4. **The residual human role.** Defining business semantics, naming the refusal classes, and deciding whether a modelled invariant is the *right* invariant. Automation removes the typing; it does not remove the judgement.

---

## 10. One sentence

> PDD is an automated code-production process in which every change must arrive with a bounded, reproducible refutation procedure; tasks are classified by the acceptance object they actually have rather than by the intent behind them; and the decision table — owned by a flow, never by a task or a file — is the unit of testing, because its combinations can be enumerated to a stated strength while a sample of them can only be believed.

---

## Appendix: the companion skill, and why it is not a sixth stage

`pdd:study` reconstructs the business branches a repository already has and leaves them, with citations, in a
per-directory `AGENTS.md`. It is deliberately outside the pipeline: no gate, no task class, no acceptance
object of its own.

- **It answers "what is", not "what should be".** Every other skill in this bundle operates on a claim about
  intended behaviour. The inventory operates on observed behaviour and its only assertion is that the citation
  resolves — mechanically checkable, which is why it can be automated without the reviewer that §6 requires for
  judgement.
- **The unit is the directory because the reader is local.** An agent about to edit a file reads the file in
  that directory; a root document three levels up is read once, at the start, and then forgotten. Nested
  `AGENTS.md` files follow the reader down.
- **One subagent per unit is the same attribution argument as §4.** A wrong row must name a directory, so the
  repair is a re-dispatch rather than an investigation.
- **Its honest limit.** A branch table cannot tell you whether a decision is the right one, whether a seam sits
  in the place a maintainer would put it, or what the product is for. It tells you where the code changes
  behaviour and what makes each change fire — the ground truth that §3's typed acceptance, §4's class table and
  §5's decision tables all assume someone already has.
- **The second run is a diff, not a study.** Once the files exist, the question changes from "what does this do"
  to "what does it do now that they do not say", and the only thing that answers it cheaply is the history the
  provenance block already names. The base is therefore per file rather than per repository — files studied at
  different times are stale by different amounts — and the classifier is one line of geometry: the deepest
  recorded unit whose directory contains the changed path owns it. The rule that keeps a refresh honest is the
  one that costs the most discipline: a row whose cited file ended the window unchanged is copied byte for
  byte, so the diff of the knowledge base reads as the diff of the code. Without it a refresh is a rebuild with
  a smaller diff, and a rebuild is how a map stops being evidence.

`pdd:archive` is the same argument applied to the *past* instead of the present. A plan records a decision once;
after two reversals the plan is worse than nothing, because it states a rule that no longer holds with an
authority no reader can see through. The archive converts that pile into a register where **one claim survives
per subject — the newest — with the rejected alternative and the quoted reason**, and then deletes the pile. The
design decision worth naming: a history that keeps both sides of a contradiction is not neutral, it is a
document that makes the reader the arbiter, and the smaller the team the more that arbitration costs. The
older claim is one `git show` away, and the deletion commit names the decisions that justified it.

---

*Applies to plugin `pdd` 1.16.1: `pdd:plan`, `pdd:decompose`, `pdd:implement`, `pdd:review`, `pdd:explain`, the
companions `pdd:study`, `pdd:archive` and `pdd:antiformalism`.*
