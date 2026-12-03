# PDD plugin rules

These rules apply while the PDD plugin is enabled.

## The skills are the workflow

- When a request matches a PDD skill's description, load that skill and follow its gates literally. A check that cannot fail is not a gate.
- Keep the business vocabulary of the request; do not replace a requirement with an implementation detail.
- Write skill outputs where the skill says (`<plan-dir>/PRD.md`, `docs/...`, `AGENTS.md`), never inside the plugin directory.

## One source of truth

- `skills/` is the canonical content. `dsh-skills/` and `plugins/pdd/skills/` are generated mirrors.
- Never edit a generated mirror. Edit `skills/` and run `python3 scripts/build-agent-plugin.py`.
- `python3 scripts/build-agent-plugin.py --check` must pass before a change is proposed as done.

## Host boundaries

- The plugin directory is read-only after install. Persistent caches and health records go under `$PLUGIN_DATA`; never write beside the plugin.
- Tool names differ per host. Use the host's own tools; the canonical skill text states outcomes, not a required tool name.
- No secrets, telemetry or network calls are required by this plugin.
