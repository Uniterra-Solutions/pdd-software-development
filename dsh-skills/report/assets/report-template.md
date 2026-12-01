# Incident report — skeleton

Copy into the host's report path (`~/thoughts/<topic>/friction/…` or `<repo>/docs/retro/…`) and fill.
Every section is required; a section with nothing to say is a sign the step was skipped.

---

```markdown
# <the incident in one line> — 2026-11-16

## Incident

<What happened, observable, with the artefact. "When refine merged six reports, the format check came
after the merge, and the first report had already been written." No adjectives, no self-assessment.>

## Guidance

- The line being followed at the time: `skills/refine/SKILL.md:64` — "<verbatim quote>"
- How it was read at the time: <one declarative sentence: what the agent believed, and why that line produced it>
- Shape: <misleading rule | silent gap | conflicting rules>

<For a silent gap: the gap — `skills/<name>/SKILL.md` has no rule about <moment>.>

## Anti-pattern

### AP-004 · Format checked only after the merge

- Trigger: when several subagent reports have to be combined into one artefact
- Wrong move: merge the six into one first, then check the format
- Why it looked reasonable: merging looks like tidying, checking looks like fault-finding; tidying first feels natural
- Right move: check each report against the spec once, and merge only after all of them pass
- Observable symptom: a round of format repairs appears after the merge is finished
- Source: 2026-11-16, refine's first live run

## Improvement

**Improvement class**: prompt fix

**Not chosen**: process fix (the merge step itself was not wrong, the order was); information fix
(the rule existed, it was in the wrong place); code fix (no script took part in this step)

**Why not a prompt fix**: <required only when a process fix is chosen>

### Landing

- `skills/refine/SKILL.md` step 5 now checks before merging; `version` 0.1.1 → 0.1.2
- The anti-pattern index gained AP-004
- Published: `<owner/repo>#<n>` (new issue) or `#<n>` (comment on an existing issue); the draft passed
  a redaction scan first (home paths, emails, IPv4, shas, veto words) and carries its `Redaction: …` line

## Regression criterion

Next time several reports are merged, a per-report check is finished before the first artefact
appears; if format repairs appear after the merge again, the fix has not held.
```

---

## Notes on filling it

- **Incident** holds only what can be observed. "I did not check first" is an interpretation; "the
  merge was complete and the check came after it" is an observation.
- **Guidance** is the load-bearing section. If no citation can be produced, the shape is a silent gap,
  and the gap names the file and the moment. A report with neither is a complaint.
- **Anti-pattern** is written for a stranger: no file names, no dates outside the source field, no
  product names.
- **Improvement** records the three rejections. Their reasons are what show the cause was located
  rather than guessed.
- **Regression criterion** is a sentence about the future, checkable by someone who was not in this
  session.
