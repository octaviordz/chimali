#!/usr/bin/env python3
"""Verify candidate binding, packet hashes, source bindings, and JUnit result."""
from __future__ import annotations
import csv, hashlib, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
EXPECTED_COMMIT="a39d8801a4a947277fe72111ef246bc8e339125e"
EXPECTED_TREE="45e3ce4f56309c2d034d994d079192893c095051"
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
   if not target.is_file() or sha(target)!=row["sha256"]: errors.append(f"source binding mismatch: {row['repository_path']}")
 meta=(ROOT/"candidate-and-run.txt").read_text(encoding="utf-8")
 if EXPECTED_COMMIT not in meta or EXPECTED_TREE not in meta: errors.append("candidate identity mismatch")
 report=ET.parse(ROOT/"runs/TEST-com.chimali.fido2.domain.model.CredentialIdRepresentationPrivacyTest.xml").getroot()
 counts={k:int(report.attrib.get(k,"0")) for k in ("tests","skipped","failures","errors")}
 if counts!={"tests":2,"skipped":0,"failures":0,"errors":0}: errors.append(f"unexpected JUnit counts: {counts}")
 if errors:
  print("FAIL\n"+"\n".join("- "+e for e in errors)); return 1
 print("PASS: candidate metadata, 3 source bindings, packet manifest, and 2/2 JUnit result verified"); return 0
if __name__=="__main__": raise SystemExit(main())
