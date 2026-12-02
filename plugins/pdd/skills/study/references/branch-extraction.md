# The machine pass for branches and state

The machine pass turns a Rust or TypeScript unit into the mechanical half of a branch row and into the unit's state vocabulary, as a lower bound that an inventory interprets rather than copies. This file teaches what the pass decides, what no parser can decide, the purity and closure vocabularies, and the exit codes.

## Invocation

```
python3 scripts/branch_map_rust.py <unit-path> | --member NAME [--root DIR]
python3 scripts/branch_map_ts.py   <unit-path> | --member NAME [--root DIR]
        [--select GLOB] [--json] [--include-tests] [--max-files N]
        [--max-branches N] [--allow-parse-errors]
```

- **`--member NAME` resolves a cargo or JavaScript workspace member by name**, and `--root DIR` sets the directory the member list is found from.
- **`--select GLOB` addresses a package root inside a member**.
- **`--json` emits the same rows for a machine reader**, `--include-tests` admits the test modules the scan skips, and `--max-files` and `--max-branches` truncate.
- **Both scripts emit the same row schema and the same closure vocabulary**, so a table from a crate and a table from a package are read the same way.

## Requirements

- **The grammars are installed into the interpreter that will run the script**: `python3 -m pip install tree_sitter tree_sitter_rust tree_sitter_typescript`, confirmed with `python3 -c 'import sys, tree_sitter; print(sys.executable)'`.
- **A machine with several interpreters may resolve `python3` to one without the grammars**, and the script then exits 2 rather than reporting a smaller table.
- **There is no degraded fallback**, because a parse that silently returns fewer branches is a gate that cannot fail.

## What the table is

- **Carriers** are the state bearers the unit declares, each with a `closure` label, and they answer which values the type can legally hold.
- **Branches** are decision sites with the predicate quoted, the reads it depends on and where each read comes from, and the writes, returns and calls the branch produces.
- **Limits** are the constructs the pass could not see through — unexpanded macros, `dyn`/generic dispatch, `any`, computed dispatch, parse errors — printed beside every table.
- **The pass decides which sites exist and what each predicate reads**, and the inventory decides which of those sites the caller can observe and what to call the behaviour.
- **The table is a lower bound and a disposition list, not the inventory**, and pasting it into `AGENTS.md` is a defect, because a row there must state a behaviour and no machine pass can name one.

## Purity is the load-bearing field

The table labels each row `pure` or `impure` and prints a `state:` line under a row whose predicate reads the receiver, so the three cases below are what may be written from each.

| Case | Meaning | What may be written from it |
| --- | --- | --- |
| `pure` | the predicate reads only parameters and locals the function assigned | "When `<predicate>`, the caller sees `<effect>`" — the trigger is a statement about the input |
| receiver state (`state:`) | the predicate reads `self.*` / `this.*` | the trigger is a statement about the receiver's state; say which field, and that the state was set elsewhere |
| `impure` | the predicate reads something outside the call — another module, config, the clock, a callee not on the pure list, or a closure's captured locals (`captured`) | the trigger is not answerable from this file; write `trigger: partial` and name the missing owner |

**A `pure` row with no `state:` flag is the only case where "under what input" has a complete answer.**

**Presenting an impure predicate as though the input determined the branch is the failure this field prevents**, because a guessed trigger reads as evidence and gets used.

## The closure vocabulary

The closure label is chosen by the kind of thing the carrier is, and it says how complete the state list is.

| Closure | Carrier | How complete the state list is |
| --- | --- | --- |
| `closed` | `bool`, Rust enum without `#[non_exhaustive]`, TS union of string/number literals, discriminated union of types, `Option`/`Result` | the set is the whole set; `bool` is `{true,false}`, and no declaration is needed |
| `declared` | string-constant blocks, TS `enum`, type aliases | someone wrote these values down; nothing enforces that they are all of them, and any literal can appear elsewhere |
| `open` | `String`/`&str`/`string`, `number`, `any`, `Vec`/`T[]` | not enumerable from source; the legal set is a schema or data-dictionary question |
| `partitioned` | numerics compared against literals | the state is not a set but an interval boundary, and the thresholds are the carrier |
| `product` | structs, interfaces | the state is the product of the fields, so the fields are enumerated and the product never is |
| `registered` | trait objects, interfaces with several implementations | the set is what the unit registers |

**A TypeScript union is `closed` at the type level and erased at runtime**, so `closed` there means closed only while every writer respects the type.

**A `declared` list read as `closed` gives a map an authoritative-looking set that a single typo can falsify**, so a row that needs a closed set records the closure with the claim.

## What no parser sees

- **Data-driven routing** — a policy table, a route table, a DI registry, or a state machine stored in data — has no `if` to find, because the decision is a lookup; a repository whose behaviour lives in configuration looks sparse here, and that sparseness is information rather than a licence to report "few branches".
- **Unexpanded macros** (`macro_rules!`, derives) and **computed dispatch** (`obj[key]()`) are counted under `# limits` per file.
- **`dyn Trait` and generic call targets** are counted, not resolved.
- **Cross-file state**: a predicate reading `config.mode` is `impure` here whatever the config file says, and the legal set lives in the config's schema.
- **`#[cfg]` alternatives** are read as written, so mutually exclusive arms appear side by side.
- **Grammar gaps**: `tree_sitter_typescript` does not yet parse `export type * from '…'` (TypeScript 5), so a package using it exits 4 with the count under `# limits`, and `--allow-parse-errors` shows what parsed.
- **A gap is recorded rather than dropped**, because a silently smaller table is a gate that cannot fail.
- **The pass names no behaviour and cannot supply the config key and default behind an `open` carrier**, and it never reads config, schema or prompt media.
- **Coverage is per medium and never "all branches"**, so a completeness claim names the media it enumerated and the media it declared out of scope.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | the unit parsed and the table covers what the parser sees |
| `2` | `tree_sitter` or a grammar is missing from the running interpreter |
| `3` | the unit or the named member was not found |
| `4` | parse errors; the tree is incomplete, so the table is not evidence until `--allow-parse-errors` shows what parsed |
