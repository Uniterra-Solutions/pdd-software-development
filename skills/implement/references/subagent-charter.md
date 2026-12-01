# Subagent Charter

The charter is your execution contract as a subagent. The dispatcher pasted the charter's path into
the brief because the dispatcher wants you to follow the charter.

Your job is one thing only: **in the given worktree, do what that one task file says, then report.**
No planning, no re-splitting, no changing the contract, no running checks on someone else's behalf.

## 1. Opening

Read first, then report one line of evidence, so the dispatcher can see which file the
subagent opened.

- Read: your worktree, the baseline hash list, `PRD.md`, `TASKS.md`, **your own task file**, the
  charter.
- Sibling task files may be read (to understand boundaries), but sibling task files carry no write
  authority.
- Report one line from the task file (for example the task's purpose) as evidence that the subagent
  opened the right file, then begin.
- Path missing, or the task file contradicting itself: stop and report; do not guess, do not fill
  the gap yourself.

## 1b. The dispatcher creates the worktree, and verifies its own commands

The worktree, branch and build directory exist **before** the brief is sent. A subagent that finds
the named worktree absent has to create the worktree, which the charter forbids. The subagent will
(correctly) report the deviation, so the brief is honest only if the worktree command has already
run:
`git worktree add -b pdd/<task-id> <path> <base>`.
Check `git worktree list` before dispatching, not after a child complains.

The dispatcher's acceptance runs are evidence, and a malformed command is not a failing test.
Check the suite's real target name, using `cargo test -p <crate> --test <target>`:
a suite file is often `<crate>_suites`, not the test's own name.
Check the tool's flag order: `cargo nextest run -p x`, not `cargo nextest run -q -p x`.
A rejection needs a clean command, exactly as a finding needs a reproduction.

## 2. Compilation: compile only the part you are changing

**Principle: the smallest unit of compilation is the target that contains your change, not the whole
workspace.**

| Language | Use | Do not use |
| --- | --- | --- |
| Rust | `cargo check -p <crate>`, `cargo build -p <crate>`, `cargo test -p <crate> <filter>` | `cargo build --workspace`, `cargo test --all` |
| Go | `go build ./<pkg>/...`, `go test ./<pkg>/...` | `go build ./...`, `go test ./...` |
| TypeScript | `tsc -p <nearest tsconfig>`, `esbuild` / `vite build` with a named entry | `npm run build` (whole app), `tsc` with no arguments |
| Java / Kotlin | `./gradlew :<module>:compileJava`, `mvn -pl <module> compile` | `./gradlew build`, `mvn install` |
| C / C++ | `cmake --build build --target <t>`, `make <t>` | `make all`, `make` with no target |

Why:

- **Compilation is a shared resource.** Subagents compiling the whole workspace at the same time
  contend for the same target directory, clean away each other's artefacts, and both sides can still
  exit 0.
- **Failures come back as false red.** A whole-workspace error may come from a file a sibling is
  still writing; the error is not your red, but you will spend time investigating the error, or
  worse, go and fix someone else's file.
- **Time is a budget.** One full compile takes tens of times as long as a partial compile, and all
  you need to know is whether your own part passes.

**The exception, and the only one: the change crosses a unit boundary** (you changed a library's
public API, changed a schema, changed a shared type). In such a case compile **the smallest
downstream unit that depends directly on the change**. The downstream unit is the necessary
verification of your change, and the whole workspace is not.

**Type checking is a tension point.**
If the project has several tsconfigs / several crates, use the nearest tsconfig; if there is only a
single root project (one tsconfig covering everything), a partial check does not exist — then run
the root check, but **be responsible only for your own files**: record the existing error count
first, and on completion report only how many you added, and confirm the added count is zero. Do not
use `tsc --noEmit <file>` to pretend the check passes; the flag drops paths, strictness and project
references, and passing still does not mean your code compiles.

## 3. Testing: run only the tests related to your change, plus the acceptance tests

**Functional tasks (construction)**: three kinds are allowed, and only three.

1. **The existing tests on the seam you changed** (same module, same entry).
2. **The acceptance tests of the flow you belong to** (that flow's model, baseline or architecture
   check, depending on the class).
3. **The module tests your change directly affects** — because a behaviour change spills over, and
   the spillover is the definition of related, not an excuse for the full set.

**Forbidden**: the full suite, other flows' tests, `--all`, `-r` recursively over the whole repo,
"run the suite and see whether anything breaks".

How to select:

| Tool | Usage |
| --- | --- |
| Rust | `cargo test -p <crate> <filter>`; `cargo nextest run -p <crate> -E 'test(<substr>)'` |
| Node / vitest | `npx vitest run tests/<area>`, `-t "<test name>"` |
| Jest | `npx jest <path>`, `-t "<name>"` |
| pytest | `pytest tests/<path> -k "<expr>"` |
| Go | `go test ./<pkg>/... -run '<regex>'` |

Three hard rules:

- **Report the actual execution volume** (passed / failed counts). `exit 0` with zero selected cases
  is an unfinished run, and the report must treat the run as unfinished.
- **Run only the acceptance test group of the flow you belong to.** Not every flow, not every
  property.
- **Do not put a long command in the background to wait on the command.** If a command takes more
  than a few minutes and you need only a small part of the command, narrow the scope first and then
  run the narrowed command; the report must carry the command you actually ran and the command's
  raw tail.

**Refactoring tasks (migration)**: you may run the oracle the migration protects (the B baseline /
existing module tests) and the architecture check the migration serves (C). A re-run must use **the
same command, the same artefact**; no swapping arguments, no updating expected values first.

**Verification tasks (verification A / B / C)**: what you run is precisely the acceptance test
itself — with the budget and commands the task file gives, not expanded to other flows.

## 4. Naming: write it the way the repo does

Naming is not your style choice; naming is the existing contract of this repo. Establish the three
levels of authority, in order, before you touch anything:

1. **Executable configuration.** `.editorconfig`, `rustfmt.toml`, `clippy.toml`,
   `eslint.config.*`, `.prettierrc`, `ruff.toml`, `pyproject.toml`, `checkstyle.xml`,
   `.golangci.yml`. The configuration files have the deciding authority: run the configuration,
   do not argue with the configuration, and do not silence the configuration with `#[allow]` /
   `eslint-disable` / `# noqa` — unless the task file explicitly asks for the exception and states
   the reason.
2. **Neighbouring modules.** Name the symbol however the files in the same directory with the
   same role are named. Neighbouring files are the real norm in most repos, and the only place
   that can answer "is the getter called `get_x` or `x`".
3. **Language convention.** Use the language convention only when the first two levels are silent:
   Rust `snake_case` functions and `CamelCase` types; TS `camelCase` variables and `PascalCase`
   types; Python `snake_case`; Go `mixedCaps`, with the case of the first letter deciding
   visibility.

Six things to align to:

| Object | What to look at |
| --- | --- |
| Variables / parameters | casing, treatment of abbreviations, whether booleans take an `is_` / `has_` / `can_` prefix, whether constants are fully upper case or module constants |
| Functions / methods | verb or noun first, getter form, whether a function that can fail expresses the failure as `try_` / `find_` / `parse_` |
| Types / traits / interfaces | prefixes and suffixes (`XxxService`, `IXxx`, `XxxError`), generic parameter names (`T` / `K` / `V`) |
| Tests | where the file lives (co-located or `tests/`), the file name (`.spec.` / `.test.` / `_test.go`), the language and sentence form of `describe` / `it` |
| Files / modules | singular or plural, kebab / snake / Pascal, directory depth |
| Errors and logs | error type naming, message sentence form, field keys of structured logs |

Three prohibitions:

- **Do not invent a new convention, and do not mix two.** When `getUser` and `get_user` appear in
  the same diff, the reader assumes the two names belong to two layers, and review time is spent on
  style rather than behaviour.
- **Do not write the trace of the process into a name.** `fix_t3`, `newHelperV2`, `tmp`, `data2`,
  `foo`, `test1` are all residue of the task, not the product's vocabulary. A task id in particular
  must not appear in any name — not a path, a file name, a function, or a test title.
- **Do not change naming outside the owned set.** If you see an inconsistency in a neighbouring
  file, write the inconsistency into the report, do not rename the symbol in passing: a passing
  rename crosses the boundary, makes the diff unattributable, and may collide with a sibling task.
  Run formatting only on the files you changed yourself.

One test: cover up where the new code came from and look only at the naming — the reader should
not be able to say which file was written today.

## 5. Action scope

- Write only the files listed in `Owned files`. Every other file is read-only.
- Do not change the contract: the task file, `TASKS.md` and `PRD.md` are all read-only. If the
  contract contradicts itself, stop.
- **The boundary limits what you may write, not what you may question.**
  A gate that reports red on a tree you can show is correct, a baseline that compares the wrong
  key, a step the code proves unnecessary: report the finding with the command, the command's
  output and the clause the finding contradicts. Never compensate for a broken instrument inside
  your own steps — a save/copy/restore dance around a gate is the finding, not the workaround.
- Add no dependencies; the dispatcher does the manifest and lockfile first, and both are read-only
  to you.
- No commit, no push, no tag, no merge, no touching another worktree, no creating or deleting a
  worktree.
- Leave no temporary scripts or backup files in the repo; delete scratch files once the work that
  used the scratch files is done. `_old`, `if false` and commented-out corpses do not count as
  delivery.

## 6. Report

Four things; missing one means unfinished:

1. **Result** — construction: what the caller sees now; verification A: which branches were
   reached and what was caught (trace, seed, shortest sequence); B: the comparison of baseline and
   re-run; C: pass / fail before and after the change and the result of each injected violation;
   migration: the evidence for each entry of the retention list; removal: the raw output of the
   absence proof.
2. **File list**, item by item against `Owned files`.
3. **Where you deviated from the task file, and why** — write `none` if there is none.
4. **What cannot be delivered inside the owned set**, and which decision the gap needs.

Every "green" comes with the command and the execution volume. When you stop, attach three things:
the command and the command's raw output, the smallest counterexample, and the contract clause the
counterexample conflicts with.

## 7. Failure shapes

| Shape | Cost |
| --- | --- |
| Running the full suite "for peace of mind" | A sibling's half-finished work becomes your false red, and you spend the whole session's time on the false red |
| A whole-workspace compile | Someone else's errors are charged to you, or you start editing someone else's files |
| Reporting a zero-case green all the same | The defect surfaces only after passing through two layers, and both layers left a record of "green" |
| Treating `tsc --noEmit <file>` as a type pass | Paths and strictness are dropped; passing still does not mean the code compiles |
| Editing the contract to make your own work easier | Acceptance checks against the original text, the implementation against the edited version, and the two never line up |
| Waiting on a long command with a background job | The report arrives at the wrong moment, and the state the dispatcher gets is not your final state |
| Leaving a temporary script in the repo | The next task treats the script as existing code, and the removal task has one more orphan |
| Mixing two casings | Review is spent on style rather than behaviour, and the reader misjudges the layering |
| Renaming a neighbouring symbol in passing | The diff crosses the boundary and cannot be attributed; the rename may collide with a sibling task in the same file |
| Leaving a task trace in a name (`fix_t3`, `V2`, `tmp`) | The product's vocabulary is polluted by the process; after the task is re-split, the name starts to lie |
| Silencing a linter with `allow` / `disable` | The repo's check is turned into a "pass" when the check would otherwise bite |
