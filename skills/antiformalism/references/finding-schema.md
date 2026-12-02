# What a finding must record

A finding is a claim that a check decides nothing, and each field below exists because omitting it changes one specific decision about that claim. A field that cannot be filled means the claim is not a finding yet.

This file is useful while a finding is being written and while a register is being read against the evidence it cites.

| Field | Content | What changes if it is omitted |
| --- | --- | --- |
| `site` | `path:line`, project-root-relative | the finding cannot be reproduced, so it is a rumour |
| `quote` | the text at that line, verbatim | the register measures the auditor's confidence instead of the file |
| `claim` | the proposition the check stands for, in one sentence | you cannot tell whether the check is about the thing or about its wording |
| `red` | the observation that would turn it red, or `never` | a check nobody has seen fail is kept by default |
| `decision` | the decision that changes when it is green, or `none` | this is the disposing fact, and without it deletion and preference are indistinguishable |
| `truth_independent` | yes or no — would it stay green if the claim were false | the tautologies survive, because they are green for the right reason by accident |
| `survives` | yes or no — would the repository keep it with the process deleted | rituals survive as tradition |
| `mechanism` | optional, one shape from `anti-patterns.md` | nothing structural, because the shape only helps the next reader recognise the class |
| `falsifier` | what observation would show the check *is* load-bearing | a good check is deleted for having no recorded red when the truth is that nobody recorded one |
| `disposition` | delete, rewrite, demote or keep with a run, and the target path | the audit ends as a reading exercise with no change to the tree |

## Rules the register obeys

- **No totals**, because a register with eleven findings and a register with one are not comparable, and presenting either as progress is the failure the audit hunts, leaving coverage — the set of units read — as the only aggregate.
- **No severity ranking**, because severity would need a scale, the scale would need a calibration, and the calibration would be the next formalism, so disposition is the ranking: deleted beats rewritten beats kept.
- **A quote that does not appear at its site is dropped with its reason**, because a row whose citation was never re-read records what the auditor believed rather than what the file says.
- **A `decision` of `none` is a kill.** A candidate with no decision attached is a preference, and a preference never reaches the disposition column.
- **Three drops with the same reason are a defect in the brief** rather than in the repository, because the same misreading produced all three.
