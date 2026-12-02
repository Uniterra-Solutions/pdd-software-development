# INCIDENTS — <the period or area in one line>

| Field | Value |
| --- | --- |
| Bug reports covered | `<plan-dir>/bugs/BUG-*.md` — <n> reports |
| Period | <first date> to <last date> |
| Commits | <range, or the commits whose fixes the period covers> |
| Excluded | <reports left out, and why: no mechanism, no fix, no date> |

## Register

One row per mechanism. Two reports share a row when they share a mechanism, and the row lists both symptoms.

| id | symptom (the user's words) | mechanism | guard that landed | area / requirement | first seen | state |
| --- | --- | --- | --- | --- | --- | --- |
| `I1` | <what the user saw> | <one sentence> | <the check or rule that now prevents it, and where it lives> | <module, flow or `REQ…`> | <date> | `fixed` / `open` / `unproven` |

## Classes that repeat

| class | members | the rule it says is missing | where that rule now lives |
| --- | --- | --- | --- |
| <the boundary or invariant the failures share> | `I1`, `I4` | <one sentence> | <the requirement, check or design rule> |

## Open

| id | why it is open | what would close it |
| --- | --- | --- |
| `I3` | <no fix landed, or the trigger is still unconfirmed> | <the command or the change that would close it> |

## Where to read more

- <`docs/history/decisions.md` for the decisions these failures caused, `docs/history/index.md` for the plans that produced them, or the `BUG` records for the searches>
