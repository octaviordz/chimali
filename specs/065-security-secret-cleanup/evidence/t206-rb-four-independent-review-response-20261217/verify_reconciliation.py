#!/usr/bin/env python3
"""Verify preserved RB review response and additive R13 reconciliation."""
import csv, hashlib, pathlib, zipfile
from collections import Counter
base=pathlib.Path(__file__).resolve().parent
incoming=(base/"incoming-SHA256SUMS.txt").read_text(encoding="utf-8-sig")
for line in incoming.splitlines():
    if not line.strip(): continue
    digest,name=line.split(None,1); name=name.lstrip("* ")
    if hashlib.sha256((base/name).read_bytes()).hexdigest()!=digest: raise SystemExit(f"FAIL incoming response hash: {name}")
if hashlib.sha256((base/"RB-four-independent-20261217.zip").read_bytes()).hexdigest()!="641485c30f150b8e81d0e946b778574e45c902e55ce03b7872e9eca4c2d305c6": raise SystemExit("FAIL incoming ZIP hash")
for line in (base/"SHA256SUMS.txt").read_text().splitlines():
    digest,name=line.split("  ",1)
    if hashlib.sha256((base/name).read_bytes()).hexdigest()!=digest: raise SystemExit(f"FAIL manifest: {name}")
with zipfile.ZipFile(base/"RB-four-independent-20261217.zip") as z:
    if z.testzip(): raise SystemExit("FAIL ZIP CRC")
    expected={"review.md","SHA256SUMS.txt","T181-harness.csv","T188-schema.csv","T188-screen.md","T241.md"}
    if {n for n in z.namelist() if not n.endswith("/")}!=expected: raise SystemExit("FAIL ZIP membership")
    for name in expected:
        local=(base/"incoming-SHA256SUMS.txt") if name=="SHA256SUMS.txt" else (base/name)
        if z.read(name)!=local.read_bytes(): raise SystemExit(f"FAIL ZIP member differs: {name}")
if (base/"SHA256SUMS.txt").resolve()==(base/"incoming-SHA256SUMS.txt").resolve(): raise SystemExit("FAIL local manifest overwrote incoming manifest")
evidence=base.parent; r12=evidence/"t206-eligibility-addendum-ta-20261217"/"t188-candidate-aware-effective-r12.csv"
with r12.open(encoding="utf-8-sig",newline="") as f: old=list(csv.DictReader(f))
with (base/"t188-candidate-aware-effective-r13.csv").open(encoding="utf-8",newline="") as f: new=list(csv.DictReader(f))
if len(old)!=96 or len(new)!=96: raise SystemExit("FAIL row count")
if [x["review_item_id"] for x in old]!=[x["review_item_id"] for x in new]: raise SystemExit("FAIL ID order")
old_fields=list(old[0]); new_fields=list(new[0]); add={"r13_effective_disposition","r13_basis"}
if [x for x in new_fields if x not in add]!=old_fields: raise SystemExit("FAIL old schema or ordering")
for a,b in zip(old,new):
    if any(a[k]!=b[k] for k in old_fields): raise SystemExit(f"FAIL preserved R12 field: {a['review_item_id']}")
    expected=a["r12_effective_disposition"]
    if a["review_item_id"]=="USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001": expected="Accepted with limitations"
    if b["r13_effective_disposition"]!=expected: raise SystemExit(f"FAIL R13 row: {a['review_item_id']}")
count=Counter(x["r13_effective_disposition"] for x in new)
if count["Accepted with limitations"]!=71 or count["Unresolved"]!=25: raise SystemExit(f"FAIL tally: {count}")
print("PASS: response manifest, ZIP CRC/members, 96-ID R12 preservation, one exact R13 change, 71/25 tally")
