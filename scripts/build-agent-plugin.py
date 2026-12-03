#!/usr/bin/env python3
"""Thin adapter: the mirror logic lives in ``core/build.py``.

    python3 scripts/build-agent-plugin.py           # sync mirrors + stamp versions
    python3 scripts/build-agent-plugin.py --check    # CI: exit 1 when a mirror is stale
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.build import main

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
