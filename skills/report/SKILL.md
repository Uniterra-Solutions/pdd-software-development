---
name: report
description: "Turns a misfired process into one abstract anti-pattern, one landed change to the process, and the public issue that keeps the class findable, where the incident is only evidence and the anti-pattern is the finding. Use when the process misfired and the incident must become a class of prevention."
version: 3.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [process, retrospective, anti-pattern, self-correction]
    related_skills: []
---

# Report — an incident into a class of prevention

## Context

- **The incident's observable timeline**, because "I was careless" explains nothing and prevents nothing.
- **The guidance behind the mistake, quoted verbatim with file and line**, in one of three shapes: a misleading rule, a silent gap whose missing file is named, or two rules that conflict and the one that won.
- **What the agent believed at the time**, as one declarative sentence naming the line that made the wrong action look correct, because the belief is the object of the fix.
- **The existing register and index** at `<repo>/docs/retro/ANTI-PATTERNS.md`, read before writing, because an id is never reused or renumbered.
- **The tracker search for the mechanism** in three or four words, with `gh issue list --repo "$REPO" --state all --search` and `--label anti-pattern`, because dedupe keys on the mechanism rather than on the incident.
- **`references/gate-discipline.md`** before filing an incident as "the check said it passed", and **`assets/report-template.md`** for the report's shape.

## Goal

One anti-pattern is named, one class of change lands, and one public issue keeps the class findable.

The anti-pattern carries six fields — trigger, wrong move, why it looked reasonable, right move, observable symptom and source — and survives the different-task test, because a pattern that names a file, a product or a date outside its source field is still an incident.

The report lands at `<repo>/docs/retro/YYYY-MM-DD-<slug>.md` and appends one line to `ANTI-PATTERNS.md` with its fresh id, its title, its date and the class chosen. It ends on a regression criterion naming the observable thing that will differ next time, because without it the next session re-litigates the incident from memory.

The issue sits in the plugin's own repository and never in the product repository the incident concerned, because the product's tracker is invisible to the next session that needs the mechanism. A mechanism match becomes a comment on the existing issue, even a closed one, and a recurrence names the regression criterion that did not hold. A mechanism with no match becomes a new `[AP-00n] <title>` issue, because a second issue for a known mechanism splits the history.

## Constraints

- **Exactly one class of change is primary** — process, prompt, information or code — and the other three are recorded as rejected with reasons, because a report that proposes four has not diagnosed anything.
- **A process fix carries the best case for the cheaper prompt fix and the observation that defeats it**, because a process change without that argument is a preference.
- **The fix is already in the files when the report is written**, with the affected skill's `version` bumped, because a fix left as a task is the report failing at its own job.
- **The public text names no person, organisation, project, path, host, identifier, price or searchable quote**, and it carries a `Redaction:` line stating what was removed.
- **Run the scrub's greps before `gh`**, and they come back clean of home paths, emails, IPv4 literals, non-GitHub URLs and bare commits — because a redaction written after publication is a retraction, not a redaction.
