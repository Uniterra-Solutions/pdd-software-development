# Drawing the history

Three shapes carry a project's history: the timeline of eras, the era flowchart when the eras branch, and the decision graph. This file is useful while a history document is being drawn, because each shape carries a convention that keeps it from claiming more than the records say.

Reusable Mermaid sources live in `visualize`'s `references/mermaid-templates.md`; this file decides what each shape carries.

## 1. The timeline — the evolution

One `timeline` per project is split by year or by era when it passes a screen, and each entry is an era id, a date, and the one clause that changed.

```mermaid
timeline
  title Project evolution, as recorded in the plans
  section 2026-09 · propositions
    E1 : task-level propositions
       : proof pair per claim
  section 2026-10 · flows
    E2 : verification by business flow
    E3 : property-based generation replaces example tables
  section 2026-11 · typed acceptance
    E4 : task classes derived from the requirement
       : two gates, model and guard
    E5 : scope audit before handoff
```

Rules:

- **one entry per `E` record**, dated, and the date is the one the record carries (never a rounded month);
- **the section names the era**, not the subsystem — a timeline of subsystems is a mindmap in disguise;
- **`undated` is allowed and visible.** A reader who sees `undated` knows to distrust the ordering; a reader who
  sees a plausible month does not;
- **no counts in the labels** ("14 decisions") — counts change whenever a record is added and the diagram then
  has to be edited to stay true.

## 2. The era flowchart — what changed, in order

When there are more than about eight eras, or when the eras branch (a decision rejected in one era returns later), the order is drawn as a `flowchart TD` instead of a timeline: era nodes are rectangles labelled `E3` with the clause under them, and the edges are "superseded by" or "revisited by".

```mermaid
flowchart TD
  E1["E1 · task-level propositions<br/>2026-09"]
  E2["E2 · verification by flow<br/>2026-10"]
  E3["E3 · property-based generation<br/>2026-10"]
  E4["E4 · typed task classes<br/>2026-11"]
  E5["E5 · scope audit<br/>2026-11"]
  E1 --> E2
  E2 --> E3
  E3 --> E4
  E4 --> E5
  classDef gone fill:#f6f8fa,stroke:#8c959f,color:#57606a
  class E1,E2 gone
```

Shading an era that no longer governs is decoration, because the register's `status` is the claim, and a shaded diagram says in its caption what the shading means.

## 3. The decision graph — what decided what

The primary diagram: every decision once, edges for `supersedes` and `caused`, so a reader can walk from the current rule back to the reason it exists.

```mermaid
flowchart LR
  D002["D002 · classes by file count<br/>superseded"]
  D004["D004 · classes by requirement kind<br/>accepted"]
  D007["D007 · flow is the unit of modelling"]
  D009["D009 · property-based generation"]
  D011["D011 · audit the cut before handoff"]
  D002 -- "superseded by" --> D004
  D007 --> D009
  D004 --> D011
  D007 --> D011
  classDef dead fill:#f6f8fa,stroke:#8c959f,color:#57606a
  class D002 dead
```

Rules:

- **one node per `D` id, exactly once**, labelled `D0nn · the decision in five words`, and the node set agrees
  with the register because either difference means one of them lost a decision.
- **two edge kinds only**: `superseded by` (a later decision replaces it) and `-->` (it caused or enabled the
  later decision), because a graph with "relates to" edges says nothing.
- **a collapsed conflict shows as one node plus a `supersedes` edge** to the claim it replaced when the older
  claim has its own id, and there is never a second competing node because the register keeps one claim per
  subject.
- **a replaced claim with no id of its own appears in the node's label** as `(replaces 2026-10-09 claim)`, and
  the `conflict:` field in the register holds both citations.
- **direction is temporal, not hierarchical**: left to right with time running left is the only reading that
  survives being added to later.
- **a graph that does not fit one screen is more history than one diagram can carry**, so it splits by year
  rather than into a hairball, and the register stays complete in one place.

## 4. What the drawings must never claim

- **A reason the records do not have**: the graph shows that D004 replaced D002, the *why* is in D004's
  `rejected` field quoted, and a label like "D004 · simpler" is an unrecorded judgement.
- **A date the records do not have**: nodes carry ids, and dates stay in the register and the timeline.
- **A supersession that was inferred**: when nothing says B replaced A, the edge is not drawn and the record
  says `relationship unknown`.
- **Coverage of a period with no plans**: the timeline starts where the first record starts, a gap is drawn as
  a gap or stated in the index, and a smooth line across it is the one thing this archive exists to prevent.
