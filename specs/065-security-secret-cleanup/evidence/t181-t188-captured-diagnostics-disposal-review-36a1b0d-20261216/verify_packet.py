#!/usr/bin/env python3
"""Verify candidate binding, source digests, packet hashes, and JUnit result."""
from __future__ import annotations
import csv, hashlib, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
EXPECTED_COMMIT="36a1b0d982ac9a4ea958d18eed86c4aab01f38d6"
EXPECTED_TREE="c7f46eaea16a2a22b836789ffea62ecf5f18008a"
def sha(p:Path)->str: return hashlib.sha256(p.read_bytes()).hexdigest()
def main()->int:
 errors=[]
 for line in (ROOT/"SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
  if not line.strip(): continue
  expected,rel=line.split("  ",1); target=ROOT/rel
  if not target.is_file() or sha(target)!=expected: errors.append(f"manifest mismatch: {rel}")
 with (ROOT/"source-bindings.csv").open(newline="",encoding="utf-8-sig") as f:
  for row in csv.DictReader(f):
   target=ROOT/row["packet_path"]
   if not target.is_file() or sha(target)!=row["sha256"]: errors.append(f"source mismatch: {row['repository_path']}")
 meta=(ROOT/"candidate-and-run.txt").read_text(encoding="utf-8")
 if EXPECTED_COMMIT not in meta or EXPECTED_TREE not in meta: errors.append("candidate identity mismatch")
 report=ET.parse(ROOT/"runs/TEST-com.chimali.fido2.testing.CapturedDiagnosticsOwnershipTest.xml").getroot()
 counts={k:int(report.attrib.get(k,"0")) for k in ("tests","skipped","failures","errors")}
 if counts!={"tests":1,"skipped":0,"failures":0,"errors":0}: errors.append(f"unexpected JUnit counts: {counts}")
 if errors: print("FAIL\n"+"\n".join("- "+e for e in errors)); return 1
 print("PASS: candidate, source bindings, packet hashes and 1/1 JUnit report verified"); return 0
if __name__=="__main__": raise SystemExit(main())
