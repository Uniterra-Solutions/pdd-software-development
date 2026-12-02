# VERIFY — <the requirement set in one line>

| Field | Value |
| --- | --- |
| Requirements from | <PRD path / issue / conversation of date / the user's dictation> |
| Code under test | <branch, commit or diff the runs exercised> |
| Environment | <the fixture, seed, clock and data set that make a run reproducible> |
| Verdict | `pass` / `pass with gaps` / `fail` — <one sentence> |

## Requirements

### <R1 — the requirement in one sentence>

| Field | Value |
| --- | --- |
| Claim | <the condition, and the input or state it quantifies over> |
| Space | <the classes, then the boundaries and sequences exercised> |
| Dropped | <combinations not exercised, and why> |
| Oracle | <where the expected answer came from> |
| Cases | <test file :: test title, or the command> |
| Observed | <what the run produced> |
| Verdict | `satisfied` / `violated` / `unverifiable` — <the observation that decided it> |

## Coverage

| Requirement | Classes | Boundaries | Sequences | Combinations | Verdict |
| --- | --- | --- | --- | --- | --- |
| `R1` | <n of m> | <n of m> | <n of m> | <pairwise / named triples / full> | <verdict> |

## Residual risk

- <the class not exercised, the combination dropped or the requirement with no oracle, with the reason>

## Next

- `pdd-review` audits whether these cases establish their requirements; the suite named above is its input.
