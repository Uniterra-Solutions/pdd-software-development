# The branch inventory

The branch inventory is the part of `AGENTS.md` that is worth reading a year later, and each row answers which decisions change what a caller gets and what makes each one fire. This file teaches what earns a row, the kinds of branch and the evidence each trigger quotes, the row schema, and what makes a trigger decidable.

## What counts as a business branch

A decision earns a row when **the caller can tell which way it went**.

- **The caller is the importer of a library, the client of a service, or the terminal of a CLI**, and an internal refactor that changes nothing that caller observes is invisible.
- **The outcomes must be nameable**: a conditional whose two outcomes cannot be named is not a branch.
- **The difference is a response body or status, a field, a side effect (write, emit, send, delete), a file on disk, a metric, or a failure mode**, and a conditional with none of these is implementation.
- **A logging level, an internal cache hit, a defensive `assert`, a loop's exit check, and a null guard that cannot fire on the public surface cost the reader attention and return nothing**, because a row for any of them buys no prediction.
- **A branch that only changes which internal helper runs is not in the inventory**.
- **Every arm of a public-path `match`/`switch`/`elif` chain earns a row or a named exclusion**, because "no branch here" and "nobody looked" are otherwise indistinguishable.

## Branch kinds and their triggers

| Kind | What selects it | Trigger evidence to quote |
| --- | --- | --- |
| **dispatch** | the request's shape routes to different handlers (`match req.kind`, a router table, a protocol line) | the match arm or route entry, plus the type or schema that makes the arm reachable |
| **mode / config** | a flag, env var or config key, with a default when unset | the read of the key, its default, and where it is validated |
| **data shape** | payload size, presence of an optional field, empty vs non-empty, cardinality | the predicate and the type invariant that permits the case |
| **policy / limit** | quota, rate limit, max depth, timeout, retry count | the constant, its unit, and the branch taken at the boundary |
| **error / retry** | failure class of a dependency call, backoff, circuit state | the error type matched, not the message string |
| **state machine** | current state before the transition (idle → running → failed) | the state enum variant and the guard predicate |
| **environment** | platform, feature build, target, store backend | the `cfg`/`sys.platform`/build-tag predicate, and what the other side does |
| **protocol / version** | wire format version, API version, capability negotiation | the version comparison and the compatibility behaviour |

A conditional that matches none of these kinds is usually the one to exclude.

## The row schema

| id | branch | behaviour (observable) | trigger (quoted) | site | example | notes |
| --- | --- | --- | --- | --- | --- | --- |
| `B01` | streaming response | body arrives incrementally, `Transfer-Encoding: chunked` | `req.mode == Mode::Stream`, default `Mode::Batch` (`config.toml:12`) | `src/handlers.rs:88` | `POST /v1/jobs {"mode":"stream"}` | cross: `pdd-core` owns the mode parser |
| `B02` | batch response | one JSON body, `200` after completion | `req.mode != Mode::Stream` | `src/handlers.rs:104` | `POST /v1/jobs {}` | the default path |
| `B03` | rejected payload | `400` + `{"error":"too_large"}` | `body.len() > MAX_BODY` (`limits.rs:9`, 8 MiB) | `src/handlers.rs:61` | `POST /v1/jobs` with a 9 MiB body | the boundary is the branch |

- **`id` is stable within the file and shared with the selection-path graph**, so a reader goes table → graph → table.
- **`behaviour` is what the caller observes in one clause**, not "calls `stream_response()`".
- **`trigger` is the predicate quoted verbatim plus every config key and default it depends on**, and two predicates that both must hold are joined with `and` and drawn as two nodes.
- **`site` is `file:line` of the predicate itself**, not of the function.
- **`example` is one concrete input or state that takes the branch**, and a row whose example the author cannot name is a guess.
- **`notes` carries `cross:` when the predicate reads state owned by another member**, `unreachable` when no input can take it, and `unknown` when the trigger could not be resolved with the searches that failed named.
- **Branches that share a config key sit adjacent in the table**, so their precedence reads as one block.

## Making the trigger decidable

A trigger is decidable when another agent can predict the branch without running the code.

- **The predicate is quoted with its `file:line`**, because the code is the authority and the prose is the index.
- **The configuration that participates is named with its default and the place it is read**, because most "why did it do that" incidents are a default nobody knew about.
- **The precedence is stated when two branches overlap**, because "stream wins over batch even when `batch=true`" is visible only when both predicates are read together.
- **The default path is the most important row**: every entry point has an arm reached when nothing matches, and that arm is the branch nobody documents and everybody depends on.
- **The default is stated as it behaves**: "reject with 400" and "silently treat the input as the first enum variant" are both rows, and the second is the one that costs an afternoon.
- **An entry point without a row, or without its default row, is not documented**.

## Boundaries

- **A cross-member branch is recorded as `cross: {member}` and not duplicated**, because the member that owns the value owns the row and two copies drift and then contradict each other inside one review.
- **A branch implemented below the directory is recorded at the boundary** as `delegates to {package_root}` with the call site, and the child maps what happens inside.
- **A branch that cannot be reached** — a feature flag the build never sets or an arm shadowed by an earlier one — carries `unreachable` and is a removal candidate.
- **A branch not reached today** — a legitimate mode nobody configures — is a row like any other, and its example states what would reach it.
- **A public library surface is a branch even when no local caller takes it**, because an exported function that documents "returns `None` if the key is absent" is taken by external callers.
