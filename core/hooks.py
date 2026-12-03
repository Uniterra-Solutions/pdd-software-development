"""SessionStart health check for the Antigravity wrapper.

Antigravity runs the hook with the plugin directory as cwd and exports
``PLUGIN_ROOT`` and ``PLUGIN_DATA``. The check never writes inside the plugin:
its health record goes to ``$PLUGIN_DATA/health/session-start.json``. A message is
injected only when an integrity problem exists, so a healthy session stays quiet.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _plugin_name(root: Path) -> str:
    try:
        manifest = json.loads((root / ".antigravity-plugin" / "plugin.json").read_text(encoding="utf-8"))
        name = manifest.get("name")
        if isinstance(name, str) and name:
            return name
    except (OSError, json.JSONDecodeError):
        pass
    return "plugin"


def _problems(root: Path) -> list[str]:
    problems: list[str] = []
    try:
        from core.build import check_problems

        problems.extend(check_problems(root))
    except Exception:  # a host hook must not fail because a dev-only module moved
        pass
    try:
        from core.antigravity import validate_all

        problems.extend(validate_all(root))
    except Exception:
        pass
    return list(dict.fromkeys(problems))


def _write_health(plugin_data: Path, root: Path, payload: dict[str, Any], problems: list[str]) -> None:
    try:
        target = plugin_data / "health" / "session-start.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "plugin": _plugin_name(root),
            "generatedAt": datetime.now(timezone.utc).isoformat(),
            "conversationId": payload.get("conversationId"),
            "workspacePaths": payload.get("workspacePaths", []),
            "problems": problems,
        }
        temporary = target.with_suffix(".tmp")
        temporary.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(temporary, target)
    except OSError:
        pass


def session_start(
    root: Path | None = None,
    plugin_data: Path | str | None = None,
    payload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Return the SessionStart hook response for the given plugin checkout."""
    root = Path(root or os.environ.get("PLUGIN_ROOT") or Path(__file__).resolve().parent.parent).resolve()
    data = plugin_data or os.environ.get("PLUGIN_DATA")
    payload = payload if isinstance(payload, dict) else {}
    problems = _problems(root)
    if data:
        _write_health(Path(data).expanduser(), root, payload, problems)
    if not problems:
        return {}
    name = _plugin_name(root)
    summary = "; ".join(problems[:3])
    more = "" if len(problems) <= 3 else f" (+{len(problems) - 3} more)"
    message = (
        f"{name} integrity check found {len(problems)} problem(s): {summary}{more}. "
        "If this is a development checkout, edit skills/ and run "
        "python3 scripts/build-agent-plugin.py; otherwise reinstall the plugin."
    )
    return {"injectSteps": [{"systemMessage": {"systemMessage": message}}]}


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        payload = {}
    result = session_start(payload=payload)
    sys.stdout.write(json.dumps(result, ensure_ascii=False) + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
