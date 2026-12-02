# Surveying branches fast

A branch survey decides which files are read, and its characteristic failure is a linear reader that transcribes every `if` it passes while the enum that selects the behaviour sits unread in another file. This file teaches the five-second filter, the breadth-first reading order, the grep cheat sheet per ecosystem, and the habits that waste the most time.

## The five-second filter

The filter asks what the outcomes are, what the caller observes differently, and whether the conditional only decides something the caller cannot observe; an answer that does not come within five seconds excludes the candidate.

- **Two outcomes that cannot be named are not a branch**.
- **A response, a field, a side effect, a file, a metric, or a failure mode is the observable difference**.
- **A cache lookup decides latency rather than output**, so it is excluded even though it changes how long the caller waits.
- **An exclusion earns one clause**, because a named exclusion list is what separates "no branch here" from "nobody looked".

## Survey order

A survey reads breadth first, and each pass stops when the next file stops adding rows.

| Pass | What it looks for | Where it usually lives |
| --- | --- | --- |
| 1 | **entry points** — the invocations a caller can make | `main`, route registration, exported handlers, CLI parsers, message consumers |
| 2 | **the selection surface** — the enum, config struct or router table that decides between them | the type definitions, the `config`/`settings` module, the router module |
| 3 | **decision sites** — where that surface is read | the files the entry point reaches, not the whole directory |
| 4 | **guards** — size, quota, auth, feature gates | middleware, `limits`/`policy` modules, build config |
| 5 | **failures** — which error class produces which response | the error enum, the response mapper |

- **Passes 2 and 5 make the survey fast and are the two most often skipped**: an enum's variant list is a branch list, and an error enum's variants on the public path are the rejection rows.
- **Reading those two files first turns pass 3 from discovery into verification**.

## Grep cheat sheet

The patterns find candidates, the five-second filter decides which become rows, and `rg` means ripgrep, which is faster than `grep -rn` on a large tree.

| Ecosystem | Entry points | Decision sites | Configuration |
| --- | --- | --- | --- |
| Rust | `rg -n 'fn main\|#\[tokio::main\]\|pub (async )?fn (new\|run\|handle\|serve)'` | `rg -n '\bmatch\b\|\bif\b\|\belse if\b'`, plus `rg -n '#\[cfg'` for build gates | `rg -n 'env::var\|Config::default\|serde\(default'` |
| TypeScript | `rg -n 'export default\|export (async )?function\|\.(get\|post\|put\|delete)\(.*=>'` | `rg -n '\bswitch\b\|\bcase \|!==\?\?\|&&\|\|\|'` | `rg -n 'process\.env\|import\.meta\.env\|z\.object'` |
| Python | `rg -n '^def (main\|run\|handle)\|@app\.(get\|post)\|@router\.'` | `rg -n '^\s*(if\|elif\|match) '` | `rg -n 'os\.environ\|getenv\|BaseSettings\|load_config'` |
| Go | `rg -n 'func main\|HandleFunc\|http\.Handle\|\.(GET\|POST)\('` | `rg -n '\bswitch\b\|\bcase \|if err != nil'` | `rg -n 'os\.Getenv\|flag\.\|viper\.'` |
| Java/Kotlin | `rg -n '@(Get\|Post)Mapping\|public static void main\|@RestController'` | `rg -n '\bswitch\b\|\bwhen \|if \('` | `rg -n '@Value\|getProperty\|@ConfigurationProperties'` |

**The config key narrows the second pass**, because the default is half the trigger:

```
rg -n 'MAX_BODY|max_body' src/            # where the constant is defined and where it is read
rg -n 'streaming' -g '!target' -g '!node_modules'
```

- **`rg -c` before reading**: ten hits is a read, and four hundred hits is a filter problem.
- **The type definitions carry most of the branch structure**, so `Mode`, `Config`, `*Error` and the router table come before the files that use them.

## Anti-patterns that cost the most time

- **Linear reading** from the top of the first file to the bottom of the last scatters the paths that matter and reads the files that define the behaviour (types, config, router) last.
- **Counting `if`s**: `rg -c '\bif\b'` produces a number that is neither the branch count nor the work left, because the filter and not the grep decides.
- **Documenting the framework**: "Axum routes the request to the handler" is true of every Axum app and tells the next agent nothing, so a survey starts where the framework stops.
- **Treating tests as the spec**: tests are evidence of intent and the code is the authority, so a test that asserts what the code no longer does is a finding rather than a row.
- **Chasing every error path**: a `?` that propagates a `DatabaseError` is one row ("dependency failure → 500"), not one row per call site.
- **Reading the whole dependency tree**: a branch owned by another member is a `cross:` note, and the other member's inventory owns the row.
- **Stopping at the first plausible table**: the first table is always missing the default path, the arm reached when nothing matches, which is the branch nobody documents and everybody depends on.
- **Padding the table**: a config field that is read but changes nothing a caller sees is excluded rather than forced into a row, because the table's unit is the observable decision and a padded inventory becomes unusable.

A table whose predicates are copied verbatim is worth more than one with twice the rows.
