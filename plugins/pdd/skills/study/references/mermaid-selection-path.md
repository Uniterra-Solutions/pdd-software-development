# The selection-path graph

The selection-path graph is a picture of selection, not of code: an entry point, the predicates on the path, and the branch that ends up running. It is the shape a branch table is drawn as, and a correct graph lets a reader walk to any branch and read the conjunction that triggers it, which is the table's `trigger` column drawn.

## Shape

One `flowchart` per entry point, top-down unless the chain is long and thin, with three node kinds and nothing else. A verified source is in `mermaid-templates.md`.

```mermaid
flowchart TD
  E1(["CLI: serve --mode &lt;mode&gt;"])
  P1{"mode == stream?<br/>config.toml:12"}
  P2{"body <= 8MiB?<br/>limits.rs:9"}
  B01["B01 streaming response"]
  B02["B02 batch response"]
  B03["B03 rejected: too_large"]
  B04["B04 rejected: bad mode"]

  E1 --> P1
  P1 -- "yes" --> P2
  P1 -- "no, known mode" --> P2
  P1 -- "unknown value" --> B04
  P2 -- "yes" --> B01
  P2 -- "yes (batch)" --> B02
  P2 -- "no" --> B03
```

| Element | Rule |
| --- | --- |
| entry point | stadium node `(["..."])`, the invocation a caller makes rather than a function name |
| predicate | rhombus `{"..."}`, the quoted predicate plus its `file:line` on a second line (`<br/>`) |
| branch | rectangle `["B{k} {behaviour}"]`, the id matching the table row exactly |
| edge label | the predicate's outcome that walks this edge: `yes`, `no`, or the value (`"mode=stream"`) |
| direction | `TD` for a pipeline and `LR` for a long thin chain, with one direction per file |

Node ids are `E{k}`, `P{k}`, `B{k}`: no spaces, no punctuation, never reused for two things. A label may hold any text, but a label containing `(`, `)`, `[`, `]`, `{`, `}`, `"`, `:` or `|` is the most common way to break a mermaid block, as the example's CLI invocation shows, so the label is either quoted whole (`B01["B01 reject (400)"]`) or uses the HTML entity for the bracket (`&lt;`, `&gt;`).

## What the graph must satisfy

- **Every table row appears exactly once as a terminal.** A branch without a terminal is a claim with no path, and a terminal without a row is a path with no evidence.
- **Every terminal is reachable from an entry point.** An unreachable terminal is either `unreachable` in the table, which is a finding, or a drawing error.
- **Every edge carries its predicate outcome.** An edge labelled "else" or carrying no label loses the conjunction, which is the only thing the graph adds over the table.
- **Every predicate node carries its `file:line`.** The graph is navigated by opening files, and a node without a site sends the reader back to search.
- **No node holds code.** `P1{"mode == \"stream\""}` is fine, while `P1{"let m = parse_mode(cfg)?; if m == ..."}` is a paste, and a paste goes stale in a diagram nobody re-reads.
- **Node ids are well formed and declared once.** No id carries two different labels, and no label carries two different ids.
- **The block is fenced `mermaid` and starts with `flowchart`.** A block whose first token is something else is not this graph.
- **The block renders.** A block that does not render is not a graph.

## Reading a selection path off the graph

The path from the entry point to terminal `B0k` is the trigger: every predicate node on it, joined with `and`, in order, with each edge's outcome applied — `yes` keeps the predicate and `no` negates it. A joined sentence that does not equal the table's `trigger` cell means one of the two is wrong, and finding which is the point of writing both.

The table and the graph are one assertion in two shapes.

## Size discipline

- **A graph that needs scrolling is a graph nobody walks.** The split has two moves, and the entry-point split comes first.
- **A file with several entry points gives each its own graph.** Two graphs that share no predicate are never merged.
- **A chain that shares one outcome is collapsed second.** Ten predicates that all lead to the same rejection become one node labelled with the outermost guard, and the rest are listed in that branch's `notes`, provided the collapse is stated so the reader knows where the detail went.
- **No node cap applies.** The signal that a graph must be split is that a reader cannot answer "what triggers `B07`?" by looking, and that signal appears long before any number does.
- **A directory whose branch map needs more than one screen has nested package roots.** The detail belongs to the child files, not to a second screen on the parent's graph.

## How a broken graph fails

A correct graph is a block that mermaid renders, and every structural condition above is necessary rather than sufficient; the gap between them is where mermaid's lexical rules live.

- **A stray `)` is invisible to every structural check.** The block has the right fence, the right opener, well-formed ids and a terminal for every row, and mermaid still refuses it.
- **A render is the only check that sees a lexical error.** A lint and a render are different strengths of evidence.
- **A render failure is fixed at the label first and at the ids second.** The cause is almost always a quote or a bracket.
- **A block that fails to render is broken regardless of what the structural check said.**

```
npx -y @mermaid-js/mermaid-cli -i AGENTS.md -o /tmp/agents-render.svg   # whole file
```
