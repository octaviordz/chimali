#!/usr/bin/env python3
"""Verify packet hashes, copied source bindings, and the row-specific JUnit result."""

from __future__ import annotations

import csv
import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COPIES = {
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/SimulatedAssessmentFixtureDisposeOwnershipTest.kt": "SimulatedAssessmentFixtureDisposeOwnershipTest.kt",
    "feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/SimulatedAssessmentFixture.kt": "SimulatedAssessmentFixture.kt",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        expected, relative = line.split("  ", 1)
        target = ROOT / relative
        if not target.is_file() or digest(target) != expected:
            errors.append(f"manifest mismatch: {relative}")

    with (ROOT / "source-bindings.csv").open(newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            name = COPIES.get(row["path"])
            target = ROOT / "inputs" / name if name else ROOT / "missing-source-map"
            if not name or not target.is_file() or digest(target) != row["sha256"]:
                errors.append(f"source binding mismatch: {row['path']}")

    report = ET.parse(ROOT / "runs" / "TEST-com.chimali.fido2.performance.SimulatedAssessmentFixtureDisposeOwnershipTest.xml").getroot()
    counts = {key: int(report.attrib.get(key, "0")) for key in ("tests", "skipped", "failures", "errors")}
    if counts != {"tests": 1, "skipped": 0, "failures": 0, "errors": 0}:
        errors.append(f"unexpected JUnit counts: {counts}")

    if errors:
        print("FAIL")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS: packet manifest, copied source hashes, and one-pass JUnit report verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
