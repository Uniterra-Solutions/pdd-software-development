# Deleting a plan

Deleting a plan removes the only working-tree copy of the evidence behind a record, so it is the one operation that re-reading cannot undo. This file is useful when a plan's history has been extracted and the directory's removal is in question, and when a removal turns out to have been wrong.

## 1. What makes a deletion irreversible

- **The working tree keeps no undo**: the directory is gone, and the git object store holds the only remaining copy.
- **A plan git never tracked has no copy at all**, so deleting it is final — which is why an untracked plan is never deleted.
- **A plan deleted before its record exists takes the evidence for that record with it**, and the record then cites a path whose content nobody can reach.
- **A commit recovers content, not a path**: git stores blobs, so `git cat-file -e <commit>:<directory>` proves nothing about a directory.
- **`git ls-tree -r <commit> -- <path>` with non-empty output is the proof that content survives**, and empty output means the deletion erased the only copy.
- **A plan path inside a record is historical after the deletion**, so the path resolves at the record's `commit` rather than on disk, and the index states that convention once so no reader mistakes a dead path for a mistake.

## 2. What must exist before a deletion

- **Coverage** means every plan is `covered` or `excluded` with a reason, no plan is missing a record, and a plan with no record is summarised first, or excluded and named.
- **No subject holds two `accepted` rows**, so the newest claim is the row and the older claim is a pointer inside it (the supersession rule in `decision-record.md`).
- **A reference sweep over every tracked file type, not only `*.md`, finds no live file outside `docs/history/` pointing at the plan**, because a checker that parses a plan-adjacent `.tsv` crashes on a missing file:

  ```
  git grep -n --fixed-strings '<plan path>' -- . ':!docs/history/*'
  ```

- **Every hit is classified**, because three classes need different handling:

  | hit | what it is | what to do |
  | --- | --- | --- |
  | a document pointing a reader at the plan | a broken link waiting to happen | rewrite it to `docs/history/decisions.md` (or the era file) when the plan goes |
  | **a script or config that READS a file inside the plan** | not a link — a dependency: the tool breaks the moment the plan is gone | move the file out of the plan to a stable home beside its consumer, repoint the reader, then execute the consumer and record its output |
  | a captured command output inside another plan | a transcript, not a pointer | rewrite the path token to where the file lives today and add an editorial note naming which words were rewritten; never silently falsify a transcript |

  The second class is the one that bites: a roster, a census or a `pins/` file that a gate script parses looks
  like a plan artefact and reads like history, but deleting it turns a green check into a crash, and a file a
  checker reads on every run is a production input, which does not live inside plans.

- **The plan is tracked**, because `git ls-files --error-unmatch <plan path>` failing leaves an untracked plan that is reported and left on disk rather than deleted.
- **The record exists before the file does not**: the plan's row already carries the decisions it produced, and the deletion only adds the commit that holds the content.

## 3. What is never deleted

| Thing | Why |
| --- | --- |
| The in-flight plan (`TASKS.md` with unfinished tasks, or a task id in the branch name) | it is current work; its task contracts cite it |
| Anything untracked | git cannot recover it; the archive's own premise fails |
| `docs/history/` itself | it is the record of record |
| `README.md`, `DESIGN.md`, `AGENTS.md`, `CONTRIBUTING.md` | living documents, read by humans and agents, not history |
| A plan with an unresolved conflict | the conflict report needs both citations until it is resolved |
| A plan whose decisions are only in code | the citation would not survive; record it first |
| Vendored or generated trees | not the project's history |

## 4. Recovering a deleted plan

- **`git show <recorded-commit>:<plan path>/PRD.md` reads one file back**, because the recorded commit is the citation of record.
- **`git checkout <recorded-commit> -- <plan path>` restores the plan into the working tree.**
- **Recovery restores content, not the justification**: a restored plan whose record called it superseded puts the archive's claim back in question, and the content alone does not settle which one is wrong.

## 5. When the deletion was wrong

- **The diagnosis names three things**: which plan, why it was needed, and which record was wrong about it being history.
- **A silent restore leaves the archive's claim standing while its evidence is back on disk**, so the record of the error accompanies the restore.
- **A restored plan that contradicts the newest record is a finding, not a rollback**, because the record is corrected together with the restore or the register and the tree disagree.
