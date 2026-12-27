#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

repository = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(repository / "tools" / "security"))
from verify_t170_process_evidence import main  # noqa: E402

if __name__ == "__main__":
    if "--evidence" not in sys.argv:
        sys.argv.extend(("--evidence", str(Path(__file__).resolve().parent)))
    raise SystemExit(main())
