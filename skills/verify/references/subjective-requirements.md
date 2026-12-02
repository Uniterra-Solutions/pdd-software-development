# Requirements with no objective standard

A requirement such as "the payment rule lives in one place" or "this module may not reach into that one" has no input domain and no oracle, so no run can decide it. It is settled by a named rule read against the code, and by nothing else. This file is useful when a requirement carries a judgement — placement, naming, coupling, a code smell — and when a finding about one has to survive a reader who disagrees.

## The rule a judgement needs

- **The rule in one sentence**, because "not good enough" is a preference that can be neither refuted nor repaired.
- **The scope it quantifies over** — which modules, packages or symbols — because a rule with no scope cannot be shown to hold or to fail.
- **What a violation looks like in the tree**, concretely enough that another reader recognises it.
- **What would show the rule broken**, which is the observation the verdict rests on.

## The mechanisms, strongest first

- **A constraint a command decides**: a dependency direction, a cycle, a public surface, a metric budget — the command returns pass or fail and the verdict quotes it.
- **A constraint no command decides yet**: the check is written first and accepted only after an injected violation reddens it.
- **A judgement**: a walk that names the files it read and the line that breaks the rule, because a script that asserts a judgement certifies rather than tests.

## The smells a requirement can name

| Smell | The observation that shows it broken |
| --- | --- |
| Duplicated rule | two places change together whenever the rule changes, and one of them is already older |
| A function that hides its rule | the reader must hold more than one screen to state what the function guarantees |
| A feature used from the wrong side | a module reads another's data in order to decide its own outcome |
| A primitive carrying a rule | a bare string, integer or map where the rule would be checkable as a type |
| An abstraction for a guessed future | one implementation, one caller, and no second use in sight |
| A dead path | no caller reaches it, and no test would notice its removal |
| A name that records the process | `fix_t3`, `V2`, `tmp`, `new`, `old`, or a task id inside a symbol |
| An error path inconsistent with its neighbours | the same failure arrives as a different type, message or key |

## Migration and removal

- **A preserved item has evidence only when an oracle shows it did not change**, because equivalence is never seen and never substitutes for the preserved list.
- **The source set and the target set are compared against the declared source and target**, because a migration that moves more than it says is a change nobody reviewed.
- **The old path has disappeared only when no `_old` suffix, `if false` or permanent coexistence is left**.
- **An absence proof is command output showing zero references**, not a statement that the tree was searched.
- **A removal takes its tests, fixtures, doc sections and config keys with it**, and a public API keeps a deprecation window.

## The reading, and what it owes

- **The declaration is read before the code**, because a reader who sees the code first persuades themselves and then reads the violation as design.
- **The walk names the files it read and the line that breaks the rule**, because a judgement that names no code is an opinion.
- **A bypass is a violation**: an `allow`, a `disable`, a violation parked in test files, or a second path around the declared entry point.
- **Severity follows the rule's weight**: a violated declared structure starts at `high`, a naming inconsistency is `low`, and a check that would mislead the next reader is `high`.
