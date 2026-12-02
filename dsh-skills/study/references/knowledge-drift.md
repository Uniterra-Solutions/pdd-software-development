# How a written knowledge base goes stale

A written knowledge base records what a tree did at the commit it read, and the tree moves after that commit; the root index is not one, because it names files and makes no claim about behaviour. This file is for the moment a map may have gone stale: it states how a refresh keeps its claims honest, which two diffs answer which question, and why a row it did not re-read must not be rewritten.

## Two diffs answer two questions

```
touched   every path named by any commit in base..HEAD, plus the working tree
net       the base against the working tree: what the tree looks like now
```

- **`touched` answers where a claim could have been invalidated.** A handler added in one commit and deleted in the next leaves no trace in `net`, yet the file it lived in was edited inside the window, and a refresh reading only `net` cannot tell that churn from a file nobody touched.
- **`net` answers whether a claim is still wrong.** A branch renamed twice inside the window ends where it started, so `net` permits no row to be rewritten on the strength of those two commits.
- **Neither diff substitutes for the other.** A refresh reading only `touched` rewrites rows whose evidence ended the window unchanged, and a refresh reading only `net` loses the audit trail of where the tree moved.
- **A path list derived from a log range is a hint, not the record.** Such a list can silently come out short, and a reader who trusts it concludes that a moved unit was untouched; `git log -p {base}..HEAD -- {unit}` is the record.

## The base is the file's own recorded commit

A file's base is the commit its `generated: {commit} @ {date}` line names, never a repository-wide tag and never another file's base. Files written at different times are stale in different amounts, and one shared base produces both failure modes at once: a directory whose claims are still true is re-read, and a directory written after the shared base is skipped although it moved after its own base.

- **The base names the tree the file describes, so a refresh records the commit it actually read.** A commit that lands while the tree is being read leaves the file claiming a tree it never saw.
- **A marked block whose base is newer than the base being compared against was written by someone else.** Rewriting that block drops a claim nobody re-read, and the base in hand describes an older tree than the file does.
- **A file that changed shape while it was being read no longer matches the claim about it.** The finding then describes a file that is not on disk, and the base is the only way to tell which version a sentence came from.
- **A base that does not resolve is not a diff question.** Rewritten history, a shallow clone and a squashed branch all leave a base outside the current history, and `base..HEAD` then includes changes that predate the map; the map is rebuilt from the whole tree instead.

## The deepest recorded unit owns the path

A recorded unit is a directory that carries an `AGENTS.md`, and the owner of a path is the deepest recorded unit whose directory contains it.

```
crates/api/src/server/handlers.rs
  recorded units: crates/api            (written first)
                  crates/api/src/server (written later)
  owner: crates/api/src/server
```

- **A parent is not refreshed for work its child owns.** Two writers on one branch from different angles make the parent's copy win by proximity, which is the drift that the nesting rule exists to prevent.
- **A parent is refreshed when a file it cites moves, even inside a child's directory.** A handoff row (`delegates to src/server/`) cites a line in the child's tree, and that line moves when the child is edited.
- **A path under no recorded unit and under no manifest-bearing directory is the repository's surface.** Workspace manifests, CI and the root `README` rarely change a branch, but they always change what the root file says.
- **A directory name does not make an unstudied unit; an entry point it owns does.** A folder with no manifest and no entry point belongs to the unit above it.

## Row life cycle

Ids are the handle every other part of the file uses: the graph terminals, the nested tables, a later reader quoting a row.

| Event in the diff | What happens to the row |
| --- | --- |
| a cited line moved, same predicate | the id stays, the `site` is updated, the trigger is re-quoted from the new line |
| the predicate changed | the id stays, the trigger is re-quoted, the behaviour is re-read against the new arm |
| the branch is gone | the row is removed and its id named as retired, and the id is never reused |
| a new branch | a new row takes the next free id, and existing ids are never renumbered |
| a new entry point | a new row set and its own graph, with the old graph left as it was |
| nothing under the unit moved | the block is not rewritten, and provenance still moves to the new base |

- **A row whose cited file ended the window unchanged is copied verbatim** — id, cells, spelling and notes — because rewording it claims that the code changed.
- **Byte-identity is measured against the committed version.** An uncommitted edit records no claim that a later reader could compare against.
- **A refresh that changes no row is a legitimate outcome.** Its only output is the provenance line, because "true at `{commit}`" is now a later commit; an empty diff is a result, not a no-op.
- **Renumbering after a removal breaks every id downstream.** Each graph terminal and each quoted id then points at a different branch, and nothing errors.
- **A changed predicate invalidates the graph node that quotes it.** A graph left with the old label contradicts the row it draws, and the contradiction is invisible to a reader who checks only one of the two.
- **A new branch's trigger is quoted from the code, and a retirement names the branch it drops.** The diff shows that something moved, never what the surviving branch means.

An inserted line that shifts two cited sites from `:20` and `:30` to `:21` and `:31` moves both rows; a third row citing an untouched file must survive byte-identical, and that is the row a careless refresh drops.

## A row cites more than its own site

A row can carry several `path:line` tokens: the `site` cell, the trigger, a `notes` cross-reference, an example. Preservation keys on the file in the site cell, so a secondary citation can point at a file that moved while the row's own file ended the window unchanged. Leaving the row alone then fails the citation read, and repairing it breaks byte-identity; both answers are defensible, which means the rule is wrong rather than the refresh.

**Preservation protects the claim, not a dead pointer.** The claim is the id, the behaviour, the trigger and the site cell.

- **The site cell, the behaviour, the trigger and every non-citation word stay byte-identical.**
- **An auxiliary pointer that no longer resolves is repaired and named.** The repair records the old line, the new one, and the line that proves it.
- **The new line is verified by its text, never by arithmetic on the old offset.** `git show {base}:{file} | sed -n '{n}p'` reads the old line, and `grep -n` finds that same text in the new tree.
- **No automated check sees a pointer that is in range but wrong.** A function pushed 49 lines down by an unrelated insertion passes every read, so the row's quoted predicate is the evidence that the row was re-read.
- **A row whose site cell moved while its file did not, or whose wording changed, is still a finding.** The tolerated repair is only the non-site pointer that can no longer resolve.

## Degenerate cases

| Situation | What the drift means |
| --- | --- |
| shallow clone | a base before the clone's root is missing from the history, and a diff that silently starts at the shallow boundary answers a different question; the base's history is fetched, or the map is rebuilt from the whole tree |
| a base that is no longer an ancestor | `git merge-base --is-ancestor` fails, and `base..HEAD` describes a different lineage; the map is rebuilt from the whole tree |
| history rewritten or a branch squashed | the recorded commit may survive in no form, so no diff can compare against it |
| a vendored directory with a pin | no path under the pinned tree moves between pin bumps, and then every path moves at once; the bump is the only event that can change what the tree says |
| the working tree is dirty | `net` includes the working tree, so the tree is read as it is, and the uncommitted part is named rather than assumed |
| a unit directory was renamed | `git mv` carries the file with its directory, while a copy loses the provenance chain and `git log --follow` stops at the copy |
| a unit was split in two | the old file is retired and both halves are new units; rows are not distributed by hand, because each file is read on its own |
| two units were merged | the survivor's file is refreshed, and the retired file's rows do not transfer, because a row belongs to the predicate's directory |
| `AGENTS.md` was never committed | no committed version exists, so preservation is unverifiable rather than verified clean |
| an `AGENTS.md` is gone from disk | a directory that still exists means the map was deleted, not that the unit was removed, and the directory is now unstudied |

## Anti-patterns

- **Re-studying the unit and rewriting the block.** The knowledge-base diff then shows churn that no code change explains, and rows nobody re-read are indistinguishable from rows that were.
- **Reading only the net diff.** A create-then-delete inside the window is invisible, and the unit looks untouched.
- **Refreshing every unit because a change list is cheap.** The list is cheap and the reading is not, and a unit whose base equals the head has no claim to update.
- **Bumping provenance without reading the diff.** The file goes quiet and looks maintained, and the next reader trusts claims nobody checked.
- **Renumbering rows after removing one.** Every graph terminal and every quoted id downstream then points at the wrong branch, and nothing errors.
- **Repairing a dead pointer by moving the site cell.** The site cell is the claim, and moving it to make a check pass changes what the row asserts.
- **Copying a contract instead of pointing at it.** A second copy of a rule drifts from the first, and the copy is the one followed while the original is the one checked.
- **Treating a touched-path list as the record.** A short list turns a moved unit into an untouched one, and the reader concludes that no work exists.
