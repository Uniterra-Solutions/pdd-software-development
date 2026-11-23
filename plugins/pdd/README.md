# PDD — Proposition-Driven Development

Eleven skills that turn an idea into a falsifiable plan, dispatch it as typed tasks, review it adversarially,
and record what the process learned. `plan` writes a behaviour-first PRD; `decompose` turns it into typed,
dispatched tasks with two gates; `implement` builds it batch by batch; `review` gives an independent verdict;
`explain` re-tells the plan to a non-engineer. `study` maps a repo into per-directory `AGENTS.md`; `archive`
folds superseded plans into one history; `report` turns an incident into one anti-pattern plus one class of
fix; `reproduce` finds a machine-checkable trigger for a bug; `brainstorm` clarifies an unfinished request;
`visualize` draws that record so its structure can be argued with.

## Install

This folder is a portable Agent Plugins 1.0 package, so several hosts read it directly:

- **Claude Code** — `/plugin marketplace add Uniterra-Solutions/pdd-software-development`, then
  `/plugin install pdd@pdd`.
- **Codex** — `codex plugin marketplace add Uniterra-Solutions/pdd-software-development`, then
  `codex plugin add pdd@pdd`.
- **Grok Build** — `grok plugin marketplace add Uniterra-Solutions/pdd-software-development`, then
  `grok plugin install pdd --trust`.
- **Muse** — `muse plugins marketplace add pdd Uniterra-Solutions/pdd-software-development`, then
  `muse plugins install pdd@pdd` and `muse plugins approve pdd`.
- **Grok Bot / Cursor** — copy this folder to `~/.cursor/plugins/local/pdd` with third-party plugin imports
  enabled, or install it from a Cursor team marketplace.

The repository README explains each route, including the Hermes Agent plugin install and how the manifests
relate. Skills arrive namespaced as `pdd:<skill>` on every host.
