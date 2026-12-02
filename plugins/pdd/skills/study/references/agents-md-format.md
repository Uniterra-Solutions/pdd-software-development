# The AGENTS.md file

An `AGENTS.md` is read by an agent about to change code in one directory and by a human onboarding, and every line in it is either a claim about present behaviour with a citation or a pointer to a child file. This file teaches the required sections of an `AGENTS.md`, the rule by which a generated block merges into a human-owned file, and the nesting that keeps a parent from restating its child.

## Required sections

The sections answer what callers get from the directory, which path a request takes, what the directory assumes will not break, the cheapest command that exercises it, and the commit it was written against.

````markdown
# {unit name}

<!-- study:begin -->
## Scope

What this directory is responsible for, in one paragraph, in terms of what callers get. Not a feature list.

## Entry points

| Entry point | Invocation | Site |
| --- | --- | --- |
| HTTP `POST /v1/jobs` | `POST /v1/jobs` | `src/handlers.rs:41` |
| CLI `serve` | `myapp serve --mode {mode}` | `src/main.rs:77` |

## Branches

| id | branch | behaviour (observable) | trigger (quoted) | site | example | notes |
| --- | --- | --- | --- | --- | --- | --- |
| `B01` | … | … | … | `src/handlers.rs:88` | … | … |

## Selection paths

```mermaid
flowchart TD
  …
```

## Invariants and traps

Rules that hold today and would not survive an innocent-looking edit: ordering, atomicity, a lock's scope, a
cache that must be invalidated before the write, a field that must stay optional for old clients. Each rule
cites the line that enforces it.

## Verify

The commands that exercise this directory, cheapest first: build, one suite, one CLI invocation.

## Nested package roots

| Path | The entry point the child owns |
| --- | --- |
| `src/server/` | its own router and handler set |

A leaf writes `None — this directory is a leaf; no deeper unit owns an entry point.`

## Provenance

- generated: `<40-char commit>` @ `<YYYY-MM-DD>`
<!-- study:end -->
````

- **`Scope` states what callers get**, because a feature list is not a scope.
- **Every `Branches` row cites a line**, because a claim with no citation is a plan or a guess.
- **`Verify` names the cheapest command first**, because an agent that must run a full suite to check one directory skips the check.

## The marked-block merge rule

`AGENTS.md` is a file humans also write — onboarding notes, dos and don'ts, contacts — and a tool that replaces the whole file destroys the only part with a maintainer.

- **The markers divide ownership**: everything between `<!-- study:begin -->` and `<!-- study:end -->` is generated and may be replaced, and every byte outside them is human-owned and is never touched.
- **A directory with no file gets the block** in the shape above.
- **A file without markers gets the block appended** at the end after one blank line, with every existing byte left untouched.
- **A file with markers gets only the block replaced**, markers included, with everything outside left intact.
- **A human rule that conflicts with a branch row is not edited**: the row's `notes` carries `contradicts: {quoted human rule}`, because the human file is the authority on what the humans meant and the inventory is the authority on what the code does.
- **The disagreement between the two is the most valuable thing the file can surface**, and resolving it belongs to the humans who wrote the rule.
- **Provenance lives inside the markers**, because "this was true at `{commit}`" is a property of the generated block rather than of the file.

## Provenance and staleness

- **`generated: {commit} @ {date}` names the tree the claims were read against**: without the commit, a reader cannot tell the file from one written against code that no longer exists.
- **Staleness is per file**, because two files in one repository were read at different times and are stale by different amounts.
- **Staleness is a diff question**: `git diff --name-only <recorded-commit>..HEAD -- {unit}/` is non-empty exactly when the unit moved after its claims were read.

## Nesting: the parent points, the child owns

| Level | Carries | Does not carry |
| --- | --- | --- |
| root `AGENTS.md` | the index of every file, repository-level rules, how to run one member's tests, where shared fixtures live | any member's branch table |
| member `AGENTS.md` | entry points, branches, selection paths and invariants of that member | the detail of a nested package root's branches |
| package-root `AGENTS.md` | the same, for its own entry points | restatements of the parent's rules |

- **A directory owns a child file when it has an entry point of its own**, not merely when it is deeper, so a package root is defined by an entry point rather than by a folder.
- **The parent names each child with one clause** ("own router and handler set") and links the path, and the child owns the rows.
- **A sentence in two files drifts**, and the deeper file wins by proximity, which is how an agent follows a rule the parent already retired.
- **A boundary branch keeps its row in the parent** as `delegates to {child}`, and the child keeps the rows for what happens inside, so both are true and neither is a copy.
- **The root index points and does not duplicate**, because a root that repeats a member's rows is a second copy that drifts.

## Language and verbatim identifiers

- **The file is written in the language the repository's documentation uses**, because an agent and a human reviewer both read it; an English repository gets English and a Chinese repository gets Chinese.
- **Identifiers stay verbatim in backticks in that language**: `Mode::Stream`, a path, a config key, an enum variant and a predicate are never translated, because a translated citation no longer resolves.

## What the file may not contain

- **A prescription**: "this module should be split" is a plan, and the inventory records what is; the closest it comes to advice is a `traps` entry naming a consequence.
- **Feature history**: "added in 2023 for the partner integration" cannot be verified from the tree and ages badly, while a commit reference in `notes` is the checkable version.
- **An architecture claim nobody checks**: a rule that matters cites the line that enforces it, and a rule with no enforcing line is recorded as `not enforced` in `Invariants` and left for the reader.
- **A child's whole branch table**: the child file owns it.
