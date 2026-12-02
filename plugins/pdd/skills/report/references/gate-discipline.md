# Five rules for a gate that could have gone red

A gate is an observation whose green result is evidence only while it could have gone red for the right reason. Each of the five rules below comes from an incident where a gate passed without testing anything, and each names the mechanism, the symptom and the move.

A rule quoted without its symptom becomes a slogan, because the symptom is what makes the rule recognisable in the next incident.

## A gate's argument names what it resolves against

**Statement**: A gate that takes a root or a base path states which artefact that argument governs, because scope and resolution are different questions and one path often answers both.

**Incident**: Nine unit documents were checked one by one against their own directory, and all nine failed with "cited file does not exist" while every cited file existed on disk; the same nine passed when the check ran at the repository root.

**Mechanism**: A citation resolves against the directory the gate is opened from, so a root narrower than a citation's crossing point fails every crossing reference, and those failures are real, reproducible and about the reader rather than the artefact.

**Symptom**: A batch of files fails with the same message while the thing being checked is visibly present on disk, because uniform failures mean the harness rather than the artefacts.

**Move**: The widest root the citations need is established before the first run on a new tree, and each error line is attributed to the file header above it.

## When two gates disagree, the rule is wrong, not the artefact

**Statement**: Two checkers demanding incompatible edits to one artefact mean ownership of its fields was never written down, so the ownership sentence is written first and both gates are changed after it.

**Incident**: One line of a document cited a moved file in a secondary field: keeping the line made one checker report the missing citation, and repairing the line made the other checker report a rewrite, and both checkers belonged to the project.

**Mechanism**: Each gate was written against a different property of the artefact, one protecting a claim and the other a pointer, and neither is wrong in isolation while the boundary between them is undefined.

**Symptom**: An exception clause appears so one gate goes quiet, and the number of such clauses grows with each recurrence, because each clause is evidence that a field has two owners.

**Move**: One sentence per gate records which field it owns and what it must not touch, and the rule and the comparison change after that sentence. An artefact edited to satisfy the gate whose author is easier to guess records the guess rather than the ownership.

## "The tool is not available" is a red gate, not a pass

**Statement**: A gate that could not run has not passed, so either an entry point that runs in this environment is provided, or the gate is recorded as not executed and the artefact as unverified through it.

**Incident**: A diagram was reported as "lint only — no chromium here", two other checks were green, the diagram carried a syntax error, and it failed to render where it was published.

**Mechanism**: Environment failures arrive in the voice of environment facts ("no chromium here"), which is exactly the voice of a legitimate constraint, and green gates from other checks then cover the gap by adjacency: three greens and one abstention read as a pass.

**Symptom**: The words "lint only", "not rendered", "unavailable in this environment" sit beside an artefact that was accepted, or a tool fails for everyone in one environment with a message that reads as a missing capability.

**Move**: The invocation that carries the environment's requirement — the flag, the config, the pinned version — is provided, and "could not run" is recorded as unverified rather than as passed, naming the missing capability and the artefact left unchecked.

## A derived list is a hint; the source it was derived from is the record

**Statement**: Any list derived from a larger fact — a diff, a log, an audit output — is a hint, and the source command with its discrepancy requirement is the record the reader works from.

**Incident**: A touched-path list omitted two units whose file counts were non-zero, the list was taken as the window's complete record, both units were reported untouched, and no error appeared.

**Mechanism**: The list is derived from a range, and a range can be short; the consumer cannot tell a short list from a quiet window, so it concludes nothing happened — the cheapest possible failure, because it produces no error at all.

**Symptom**: A report of "unchanged" for an item whose stated count is non-zero, or a reading instruction that offers only the list.

**Move**: The hint is stated with the authoritative command beside it and with the rule that a disagreement is reported and the source is what the reader works from. The command sits first in the read order, not the list.

## A deletion sweeps every tracked file type and protects what other tools read

**Statement**: Before a path is deleted, the sweep covers all tracked files and its hits are classified into links to rewrite, tools that read a file inside the path, and transcripts to annotate; a file any tool reads on every run is a production input and does not belong inside the thing being deleted.

**Incident**: A closing sweep filtered to `*.md` missed a roster `.tsv` that an unrelated checker parsed on every run; the file was deleted with its directory, and the next checker run failed on a missing file with an error that pointed at the checker.

**Mechanism**: "Reference" is defined by the consumer rather than by the extension, so a sweep scoped to the file type being deleted finds the readers that look like the deleted thing and misses the readers that do not.

**Symptom**: After a deletion, an unrelated tool or gate fails on a missing file, and the error points at the tool rather than at the deletion.

**Move**: The sweep runs without an extension filter; consumed files move to a stable home beside their consumer before the deletion, the consumer is rerun and its output recorded, and the deletion follows.
