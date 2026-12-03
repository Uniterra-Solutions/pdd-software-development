#!/usr/bin/env python3
"""Validate the Antigravity wrapper without requiring the ``agy`` CLI.

Checks the native manifest against the published schema constraints, then the
skills, agents, rules, hooks and MCP config for the paths and frontmatter
Antigravity reads. ``agy plugin validate --strict .`` remains the authority when
the CLI is available; this script is the offline gate.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.antigravity import main

if __name__ == "__main__":
    raise SystemExit(main())
