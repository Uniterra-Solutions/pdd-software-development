# BUG-<n> — <the failure in one line>

| Field | Value |
| --- | --- |
| Bug | `BUG-<n>` |
| Plan | `<plan-dir>/` |
| Status | `open` / `fixed in <commit>` |
| First seen | <date — the user report, the failing suite, the incident> |
| Fingerprint | <the exact observable that defines "reproduced": exception type and message, frames, error code, assertion id> |
| Red commit | `<sha>` — the failure reproduces here |
| Green commit | `<sha>` — the failure is absent here |
| Reproducer | `<path>` — the pinned case, or `none` while the search runs |
| Search record | <where the space, the ladder and the run record live> |

## 1. What the bug looks like

<The manifestation in one paragraph: who does what, and what they see instead of what they expected. State
the fingerprint in prose and name the commit that shows the failure red. A reader who cannot picture the
failure cannot judge the fix.>

## 2. What the bug is

<The defect in one sentence, then the evidence for that sentence: the code that carries the defect with
`file:line`, and the expectation or invariant the code breaks. Name the requirement or the check that should
have caught it, or state that nothing could have.>

## 3. Why it happens

<The mechanism, step by step: which conditions the trigger satisfies, how each condition reaches the
defective line, and why the defect survives every earlier check. Name the missing guard, the unstated
boundary, or the transition that should never have been legal, because "why" is the part that generalises to
the next bug of the same shape.>

## 4. Suggested fix

<The smallest change that removes the mechanism rather than the symptom, the declarative guard that makes the
class red at step 0 next time, the class of task that owns the repair, and the command that shows the fix
held. State what the fix does not cover, because an unbounded fix is a rewrite wearing a suggestion.>
