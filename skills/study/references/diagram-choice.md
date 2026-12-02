# Choosing the diagram

A diagram earns its place by answering a question that a table cannot, and a shape that answers a different question silently drops information. This file decides the picture a unit's notes need: whether a diagram should exist at all, which shape answers which question, what each shape cannot show, and the rules every diagram obeys.

One selection-path flowchart per entry point is the default shape, and any other shape has to earn its place by answering a question the flowchart cannot.

## Which question a shape answers

Verified sources for every shape below are in `mermaid-templates.md`.

| The question the picture answers | Shape | Source |
| --- | --- | --- |
| "Which branch runs for this input, and what makes it run?" | selection path (`flowchart TD`) | §1 |
| "Who decides this, and where is the handoff?" | swimlanes | §7 |
| "In what order do the calls happen, and what is skipped?" | sequence | §2 |
| "Which states are legal, and what moves between them?" | state | §3 |
| "Which variants of this type exist?" | class (enums, traits, implementations) | §4 |
| "What does the stored data look like, and which row wins?" | ER | §5 |
| "Which requirement does this branch serve, and what checks it?" | requirement | §6 |
| "Which service does this unit talk to?" | architecture | §8 |
| "Which layer may import which?" | block | §9 |
| "What is this unit made of, before going deeper?" | mindmap | §10 |

Two diagrams per entry point is the practical ceiling — the selection path plus at most one structural diagram, when the unit's branches are mostly type branches — because a third diagram usually means two entry points were merged into one picture.

## When not to draw

A diagram that restates a table one-for-one, without adding a traversal, is noise: it doubles the maintenance and halves the trust when the two drift.

- **One branch is a table row.** A flowchart of a single `if` is a picture of a sentence.
- **A list is a table.** More than about seven sibling items with no ordering is a table, not a graph.
- **A value question belongs in a table.** Numbers, counts and proportions gain nothing from a node.
- **One fact does not need two diagrams.** The shape that answers the more expensive question wins, and the rest are links.
- **Colour is not a distinction.** The id and the label carry the meaning, and a difference visible only in colour disappears in print, in dark mode and for some readers.

## What each shape cannot show

A wrong shape silently drops information rather than failing, and the table below is what that failure looks like.

| Shape | Cannot show | Use instead |
| --- | --- | --- |
| flowchart | data shape, cardinality, storage | ER or class |
| sequence | which predicate decided the branch, because it shows only that a message happened | flowchart, or the predicate as an arrow label |
| state | concurrency or two owners of one state | swimlanes, plus an invariant in the table |
| class | runtime order or config defaults | flowchart or sequence |
| ER | control flow or which branch reads the row | flowchart, with the row named in the trigger |
| mindmap | predicates, ordering, or anything with a direction | flowchart |

## Rules every diagram obeys

- **A node id comes from the branch table.** A node labelled `B07` asserts that row `B07` exists, and the reader compares the two sets.
- **Every edge says why it was taken.** The label is `yes`, `no` or the value; an unlabelled edge loses the conjunction.
- **A predicate node carries its `file:line`.** The diagram is navigated by opening files, and a node without a site sends the reader back to search.
- **A node is a thing a caller observes or the predicate that selects it.** Code and function names are neither, and a pasted expression goes stale in a diagram nobody re-reads.
- **The direction is declared once per file.** `TD` suits a pipeline and `LR` a long thin chain, and the file keeps the direction it declared.
- **A diagram committed next to code uses a stable type.** Beta types belong to a local document or to a renderer version that is known, and `mermaid-templates.md` lists the tiers.
- **A block that does not render is not evidence.** A lint pass is not a render, so a lint-only check leaves the block unproven.

## Two worked choices

**A handler module with a mode enum, a size limit and an auth guard.** The question is "which branch runs", so one selection-path flowchart per entry point covers it: three predicates, four terminals including the default. The enum is visible in the predicate labels, so the enum needs no class diagram, and drawing one would create a second place where the variant list goes stale.

**A worker package whose behaviour is a job state machine, driven by a queue.** The question is "is this transition legal", so one state diagram with the guard on each edge answers it. A selection-path flowchart would repeat the same edges as predicates and say nothing about the states, so the flowchart is drawn only for the one entry point that is not state-driven, the cancel handler.
