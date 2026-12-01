# TASKS — <slug>

| Field | Value |
| --- | --- |
| PRD | `<path/to/PRD.md>` |
| Date | <YYYY-MM-DD> |

## 1. DAG

```mermaid
flowchart TD
  subgraph C["Construction"]
    T1["T1 construction · <seam>"] --> T2["T2 construction · <seam>"]
    T1 --> T3["T3 construction · <seam>"]
  end
  subgraph V["Verification"]
    V1["V1 verification A · <flow> model"]
    V2["V2 verification B · <flow> baseline"]
    V3["V3 verification B/C · <flow> rerun"]
  end
  subgraph M["Migration / removal"]
    M1["M1 migration · <source → target>"]
    R1["R1 removal · <old path>"]
  end
  T2 --> G1{"model gate"}
  T3 --> G1
  G1 --> V1
  V2 --> G2{"guard gate"}
  G2 --> M1
  M1 --> V3
  M1 --> R1
```

An edge `A --> B` means **B depends on A**, so B starts only after the main agent has accepted A. A gate
node has no owner and no files, and the gate draws the ordering rule into the graph. Siblings with no
edge between them run in parallel.

The waves are derived as `depth(n) = 1 + max(depth(parents))` with roots in wave 1, and the main agent
recomputes the waves after every edge change, because a hand-written wave list contradicts the graph at
the first edge change. The DAG names the critical path and its length, so the owner can see which chain
constrains the schedule.

## 2. Task register

| Task | Class | Title | Depends on | Files owned | REQs | Seam / flow | File |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `T1` | construction | <title> | — | `<path>` | `REQ-...` | `<file:function>` | [`tasks/T1-<slug>.md`](tasks/T1-<slug>.md) |
| `V1` | verification | <flow model> | `G1` | `<model>`, `<harness>`, `<pin>` | `REQ-...` | `<flow>` | [`tasks/V1-<slug>.md`](tasks/V1-<slug>.md) |
| `M1` | migration | <source → target> | `G2` | `<src>`, `<dst>` | `REQ-...` | `<file>` | [`tasks/M1-<slug>.md`](tasks/M1-<slug>.md) |
| `R1` | removal | <old path> | `M1` | `<deleted>`, `<callers>` | `REQ-...` | `<file>` | [`tasks/R1-<slug>.md`](tasks/R1-<slug>.md) |

The register writes every dependency id out, because a range such as `V02`–`V06` leaves whether `V04` is a
parent unreadable. The register equals the DAG task by task, and that equality is checked by reading one
against the other.

## 3. Task files

One file per task sits under `tasks/`, the filename is prefixed by class (`T` construction, `V`
verification, `M` migration, `R` removal), and the number is zero-padded so lexicographic order equals
dispatch order. Each file states what the task does, why the task exists and how the code changes, and
carries the class, the seam or flow, the owned set, the ordered steps and the report format; those
answers make each file self-sufficient for a subagent.

The index does not restate a task body, because a second copy drifts and the subagent follows whichever
copy it read last.

## 4. Requirement trace

| REQ | Kind | Construction task | Seam | Verification task | Migration / removal |
| --- | --- | --- | --- | --- | --- |
| `REQ-F-...` | functional | `T1` | `<file:function>` | `V1` (modelling) | `—` |
| `REQ-A-...` | architectural | `—` | <the module range it quantifies> | `V0` (architecture check) | `M1` / `R1` |

Every PRD requirement appears at least once. A functional requirement is verified by modelling, and an
architectural requirement is verified by an architecture check whose seam column names a module range
rather than an entry point, because the requirement quantifies structure.

A functional requirement with no verification task is a flow nobody models, and an architectural
requirement with no C task is a wish nobody decides. Both are written as deliberate gaps with the reason,
never as a blank cell.

## 5. Gates and dispatch

**The model gate (`G1`)** opens A-class verification only after the main agent has accepted every
construction task that verification covers.

**The guard gate (`G2`)** requires two things before migration or removal: the B-class behavioural
baseline is recorded and frozen read-only, and the C-class architecture check exists and is all green.
After the change both rerun with the same command and the same artifact, behaviour is compared bit for
bit, and the architecture check must still pass.

Dispatch happens only when the main agent has accepted every dependency, never when a subagent reported
success.

## 6. Coupling exceptions

| Task | Why it is not one unit | Compensation |
| --- | --- | --- |
| — | none | the cut follows the rules |

An exception exists only for an identifiable coupling: an artefact generated together with its source, a
repo's layering threshold, one seam whose success and rejection are inseparable, a harness collecting its
fixtures from one file. The exception never merges two independently shippable behaviours, and the
exception never exists to hit a number.

## 7. Scope audit (before handoff)

| Auditor | Tasks audited | Neighbours read | Findings | Adopted | Rejected |
| --- | --- | --- | --- | --- | --- |
| `A1` | `T1` `T2` `V1` | `V0` | 1 (`T2`) | 1 | 0 |
| `A2` | `V0` `M1` `R1` | `V1` | 0 | — | — |

One auditor reads one seam boundary, with both sides of the boundary in front of the same reader;
construction tasks that touch nothing shared are sampled, and the sample is named. The union of slices
equals the register. Brief, questions and finding table: `references/scope-audit.md`.

A finding closes only by a disposition: adopted as a dated amendment on that task (id kept, DAG, register
and waves refreshed), or rejected with the reason recorded. Amended tasks are re-audited, untouched tasks
are not, and a cut with zero findings reports zero rather than leaving the row blank.
