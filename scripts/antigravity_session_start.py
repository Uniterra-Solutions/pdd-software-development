#!/usr/bin/env python3
"""Antigravity SessionStart adapter: stdin JSON -> ``core.hooks`` -> stdout JSON.

Antigravity runs this from the plugin root with ``PLUGIN_ROOT`` and ``PLUGIN_DATA``
exported. The health record is written only under ``PLUGIN_DATA``.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.hooks import main

if __name__ == "__main__":
    raise SystemExit(main())
