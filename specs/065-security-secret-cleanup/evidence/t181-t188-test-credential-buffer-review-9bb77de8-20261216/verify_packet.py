#!/usr/bin/env python3
"""Verify candidate binding, source copies and the test credential cleanup report."""
from __future__ import annotations
import csv,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
COMMIT="9bb77de82545fdb78b6f07453a3d01601bc2aa79";TREE="ef879141c65453da4748afb007e3d6baa175a8d7"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 errors=[]
 for line in (ROOT/"SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
  if line.strip():
   h,r=line.split("  ",1);q=ROOT/r
   if not q.is_file() or sha(q)!=h:errors.append("manifest: "+r)
 with (ROOT/"source-bindings.csv").open(newline="",encoding="utf-8-sig") as f:
  for row in csv.DictReader(f):
   q=ROOT/row["packet_path"]
   if not q.is_file() or sha(q)!=row["sha256"]:errors.append("source: "+row["repository_path"])
 m=(ROOT/"candidate-and-run.txt").read_text(encoding="utf-8")
 if COMMIT not in m or TREE not in m:errors.append("candidate identity mismatch")
 a=ET.parse(ROOT/"runs/TEST-com.chimali.fido2.testing.TestCredentialIdsOwnershipTest.xml").getroot().attrib
 c={k:int(a.get(k,"0")) for k in ("tests","skipped","failures","errors")}
 if c!={"tests":1,"skipped":0,"failures":0,"errors":0}:errors.append(f"test counts: {c}")
 if errors:print("FAIL\n"+"\n".join(errors));return 1
 print("PASS: candidate, 2 source bindings, manifest and 1/1 JUnit verified");return 0
if __name__=="__main__":raise SystemExit(main())
