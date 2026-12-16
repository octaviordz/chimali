#!/usr/bin/env python3
"""Verify T181 paired-device row-deletion packet and evidence bindings."""
from __future__ import annotations
import csv,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
COMMIT="f2bb17b099f603c6a5a8fc397987d9468d126e23"; TREE="6b575197d4c204cb83fe2717e2c388a4bf719e5b"
def sha(p:Path): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 errors=[]
 for line in (ROOT/"SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
  if line.strip():
   expected,rel=line.split("  ",1); target=ROOT/rel
   if not target.is_file() or sha(target)!=expected: errors.append(f"manifest mismatch: {rel}")
 with (ROOT/"source-bindings.csv").open(newline="",encoding="utf-8-sig") as f:
  for row in csv.DictReader(f):
   target=ROOT/row["packet_path"]
   if not target.is_file() or sha(target)!=row["sha256"]: errors.append(f"source mismatch: {row['repository_path']}")
 meta=(ROOT/"candidate-and-run.txt").read_text(encoding="utf-8")
 if COMMIT not in meta or TREE not in meta: errors.append("candidate identity mismatch")
 counts={k:int(v) for k,v in ET.parse(ROOT/"runs/TEST-com.chimali.fido2.data.database.PairedDeviceSchemaCleanupTest.xml").getroot().attrib.items() if k in ("tests","skipped","failures","errors")}
 if counts!={"tests":1,"skipped":0,"failures":0,"errors":0}: errors.append(f"unexpected test counts: {counts}")
 if errors: print("FAIL\n"+"\n".join("- "+x for x in errors)); return 1
 print("PASS: candidate, 3 source bindings, hashes and 1/1 JUnit verified"); return 0
if __name__=="__main__": raise SystemExit(main())
