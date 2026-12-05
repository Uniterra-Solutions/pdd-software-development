---
name: antiformalism
description: "Turns a repository's regime of checks into one AUDIT.md that names every check whose green and whose red are both uncorrelated with the truth of the claim it stands for, and states what happens to each. Use when a repo's checks may have outlived their propositions."
version: 3.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, audit, verification, process]
    related_skills: [review, study, report, plan]
---

# Antiformalism — find the checks that decide nothing

## Context

- **The in-scope path set**: the tracked tree minus the vendored and generated directories, partitioned into units of one purpose and one reader, with every path in exactly one unit.
- **Four questions per check**, because a check is only as good as its answers: can you name the observation that would turn it red, and has it ever been red; if it is green, which decision changes; would it stay green if the claim were false; and would the repository keep it if the process that produced it were deleted tomorrow.
- **A reader who does not share the belief and was given no expected answer**, because an author auditing their own check certifies it, and a reader handed the taxonomy finds the taxonomy (`references/auditor-independence.md`).
- **The reference files**: `references/auditor-independence.md` for what corrupts a read, `references/anti-patterns.md` for the eight shapes, and `references/finding-schema.md` for the fields a finding must record, with `assets/AUDIT.md` for the register's shape.

## Goal

The run produces one `AUDIT.md` recording the partition, the findings, the drops, the dispositions and what was not read, built from `assets/AUDIT.md`. It names every check whose green and whose red are both uncorrelated with the truth of the claim it stands for, and states what happens to each.

Every finding takes exactly one disposition: **delete** with the question it failed, **rewrite** the criterion as an observation that can go red, **demote** to an index that is rebuildable and gates nothing, or **keep** with one recorded red. A check whose removal changes nothing is a preference and is dropped without a record.

## Constraints

- **Every finding quotes a `path:line` that was opened and re-read**, because a quote nobody checked measures a reader's confidence rather than the file.
- **Every finding names the decision its removal changes**, because a finding that changes no decision is not a finding.
- **Write the observation that would show a load-bearing check is doing work before deleting it**, and a plausible unrecorded observation makes the disposition "keep, attach a run" — because a deletion that destroys the only evidence the check worked cannot be undone.
- **Coverage is a set comparison over paths**, never a count of findings, because a quota is a fabrication prompt.
- **A rule rather than a leftover** — one sentence behind the same mistake in five places — goes to `pdd-report` with this audit's evidence, because a repeated mistake is a process defect and belongs in the anti-pattern register rather than here.
