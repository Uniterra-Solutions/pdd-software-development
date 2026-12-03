"""PDD — Proposition-Driven Development, shipped as bundled Hermes skills.

Each directory under ``skills/`` that contains a ``SKILL.md`` is registered with
``ctx.register_skill()``, which makes it loadable as ``skill_view("pdd:<name>")``.
Registered skills are read-only: they are never copied into ``~/.hermes/skills/``
and cannot be edited (or curated) there.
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
