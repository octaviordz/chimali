#!/usr/bin/env python3
import csv,subprocess,sys,hashlib
from pathlib import Path
base=Path(__file__).resolve().parent; repo=base.parents[3]
for line in (base/"SHA256SUMS.txt").read_text().splitlines():
    digest,name=line.split("  ",1)
    assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest, f"manifest mismatch: {name}"
commit="5e1a51dcc3f596cfb893f6177d5b914079ed129f"; tree="74bd66f8195204095968b0484127be29b6643e24"
assert subprocess.check_output(["git","-C",str(repo),"rev-parse",commit+"^{tree}"],text=True).strip()==tree
rows=list(csv.DictReader((base/"t188-exact-candidate-5e1a51-overlay.csv").open(encoding="utf-8",newline="")))
expected={"USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001","INV-REMOVAL-U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001","INV-REMOVAL-U-CORE-PASSKEY-REPOSITORY-API-001","INV-REMOVAL-U-CORE-PASSKEY-SERVICE-API-001","INV-REMOVAL-U-CORE-PASSKEY-USECASE-API-001","INV-REMOVAL-U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001","INV-REMOVAL-U-CORE-PASSKEY-DIAGNOSTIC-TEST-001"}
assert {r["review_item_id"] for r in rows}==expected and len(rows)==7
assert all(r["candidate_commit"]==commit and r["candidate_tree"]==tree and r["reviewer_disposition"]=="Accepted with limitations" and r["formal_review_status"]=="Eligible after intake verification" for r in rows)
source=base.parents[0]/"t206-eligibility-addendum-ta-20261217"/"candidate-specific-eligibility-overlay.csv"
with source.open(encoding="utf-8-sig",newline="") as f: originals=[r for r in csv.DictReader(f) if r["task"]=="T188" and r["candidate_commit"]==commit]
assert len(originals)==7
for orig in originals:
    derived=next(r for r in rows if r["review_item_id"]==orig["review_item_id"])
    assert all(derived[k]==v for k,v in orig.items()), "source overlay altered: "+orig["review_item_id"]
print("PASS: exact 5e1a51dc tree and seven eligible T188 decisions; no transferred rows")
