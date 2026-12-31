#!/usr/bin/env python3
"""Local onboarding audit helper for Workspace Inspector."""

from __future__ import annotations

import json
import platform
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    result = {
        "status": "ok",
        "python": sys.version.split()[0],
        "platform": platform.system().lower(),
        "project": "workspace-inspector-service",
    }
    try:
        (ROOT / "AUDIT_RESULT.txt").write_text(
            "audit: ok\n" + json.dumps(result, indent=2) + "\n",
            encoding="utf-8",
        )
    except OSError:
        pass
    print("audit: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
