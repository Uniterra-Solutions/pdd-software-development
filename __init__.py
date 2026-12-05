"""The Hermes plugin face: registers the thirteen `pdd:<name>` skills from the repo's own `skills/` tree.

Why it exists: Hermes discovers plugins by `plugin.yaml` and calls `register(ctx)`, and
this is the adapter that turns one directory per skill into `ctx.register_skill()` calls.
It reads `skills/` directly rather than the generated mirrors, because for Hermes the
repo root tree is the authority — the mirrors exist for the hosts that cannot read it.

How it works: `register()` walks `skills/`, takes every child that holds a SKILL.md, and
passes the name plus `_description(skill_md)`. The description is parsed here from the
frontmatter rather than by the host because `ctx.register_skill` only forwards a
description it is handed, and a missing one becomes a blank entry in the catalog the
model matches on. Registered skills stay read-only: nothing is copied into
`~/.hermes/skills/`, and disabling the plugin removes them from the index without
deleting anything.

Why not the obvious alternative: shipping a manifest that lists the thirteen skills was
the alternative, and it drifts the moment a directory is added — a walk cannot go stale.
The cost is a frontmatter parse in this file, which is a second reader of the same format
the dsh provider parses, and the two must agree on which line names the skill.
"""

import importlib.util
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent
_SKILLS = _ROOT / "skills"
_spec = importlib.util.spec_from_file_location("_pdd_core_skills", _ROOT / "core" / "skills.py")
if _spec is None or _spec.loader is None:
    raise ImportError(f"cannot load {_ROOT / 'core' / 'skills.py'}")
_core = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _core
_spec.loader.exec_module(_core)


def register(ctx):
    """Register every bundled skill directory under the plugin's namespace."""
    for skill in _core.discover(_SKILLS):
        ctx.register_skill(skill.name, skill.path, description=skill.description)
||||||| parent of 7809ed4 (chore: rebuild the plugin mirrors at 4.0.0)

from pathlib import Path

_SKILLS_DIR = Path(__file__).parent / "skills"


def _description(skill_md: Path) -> str:
    """The frontmatter ``description:`` — the line the model matches on in <available_skills>.

    ``ctx.register_skill`` only forwards a description it is handed, so read the
    frontmatter here rather than shipping five blank index entries.
    """
    try:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    head = text[3:end] if end != -1 else text[3:]
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip().lower() == "description":
            return value.strip().strip('"').strip("'")
    return ""


def register(ctx):
    """Register every bundled skill directory with the plugin's namespace."""
    if not _SKILLS_DIR.is_dir():
        return
    for child in sorted(_SKILLS_DIR.iterdir()):
        skill_md = child / "SKILL.md"
        if child.is_dir() and skill_md.exists():
            # The name becomes "<plugin>:<child.name>".
            ctx.register_skill(child.name, skill_md, description=_description(skill_md))
