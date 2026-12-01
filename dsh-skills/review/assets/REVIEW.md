# REVIEW — <slug>

| Field | Value |
| --- | --- |
| Plan | `<plan-dir>/` |
| Target | <branch / commit range / diff / module list the review read> |
| Date | <YYYY-MM-DD> |
| Reviewers | <unit id — reviewer type — scope (task ids)> |
| Functional verdict | `pass` / `pass with findings` / `fail` — <one sentence> |
| Architectural verdict | `pass` / `pass with findings` / `fail` — <one sentence> |

**Read this first.** <Two or three sentences: what the review covered, what it could not cover, and the one
finding that decides whether the plan can proceed. A verdict the reader has to assemble from the sections is
a verdict the reader will assemble wrongly.>

## Findings

One block per finding, ordered by severity. A finding changes the plan's outcome or it is not a finding. A
clean review writes "no findings" under this heading rather than leaving the section empty, because an empty
section reads as an unfinished review.

### R-<unit>-<n> · <the finding in one sentence>

| Field | Value |
| --- | --- |
| Axis | functional \| architectural |
| Layer | intra-module \| cross-module \| integration \| plan |
| Task | `<task id>` |
| Requirement | `<REQ-…>` — the requirement this finding breaks |
| Severity | critical \| high \| medium \| low |
| Confidence | confirmed \| unproven |

**What it is.** <Expected: … Actual: … at `file:line`. State the minimal input or sequence that shows the
difference, and the command that reproduces it. A reader who cannot rerun the command has an opinion rather
than a finding.>

**Why it violates the PRD.** "<the PRD sentence, quoted verbatim>" — <the requirement id it breaks, and for
an architectural finding the declared rule. One clause, quoted rather than paraphrased, because a paraphrase
of the rule is a different rule.>

**Impact.** <What deviates from what the owner approved, who meets the deviation and when, and what the
deviation costs. State the consequence, because a severity word is not an impact.>

**Repair.** <The smallest change that closes the finding, which class of task owns the repair, and the
command that would show the repair held. The review stops at the suggestion: `pdd-decompose` opens the
repair as a task.>

## Unproven

| Id | Risk | What would prove it |
| --- | --- | --- |
| `R-<unit>-<n>` | <the suspicion, in one sentence> | <the experiment that would settle it> |

## Plan defects

| # | Defect | Where | Consequence |
| --- | --- | --- | --- |
| P1 | <the promise nothing can check> | <PRD §, task id> | <the deviation this defect will hide> |

## Unreviewed scope

- <what was not reviewed, and why: no model, no oracle, excluded by the three-task cap, or out of the target>
