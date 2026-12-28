#!/usr/bin/env python3
"""Verify transferable c90 T170/T172 review addendum files."""
from __future__ import annotations
import csv, hashlib, json, xml.etree.ElementTree as ET
from pathlib import Path
HERE=Path(__file__).resolve().parent
COMMIT="c90dcff66996510ae0f74a2b2fbf94654fe0fc55"
TREE="fac6ddcd75d9f2b6b84023a50e7e010af0a956e2"
def sha(p:Path)->str: return hashlib.sha256(p.read_bytes()).hexdigest()
def main()->None:
    for line in (HERE/"SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        if not line.strip(): continue
        expected,relative=line.split("  ",1); path=HERE/relative
        if not path.is_file() or sha(path)!=expected.lower(): raise ValueError(f"hash mismatch: {relative}")
    binding=json.loads((HERE/"candidate-binding.json").read_text(encoding="utf-8-sig"))
    if binding["candidate"]!={"commit":COMMIT,"tree":TREE}: raise ValueError("candidate binding mismatch")
    rows=list(csv.DictReader((HERE/"review-response-template.csv").open(encoding="utf-8-sig",newline="")))
    if [r["review_item_id"] for r in rows]!=["T170-CLIPBOARD-C90","T172-VAULT-HEAP-C90"]: raise ValueError("review rows mismatch")
    fields=("reviewer_disposition","reviewer_evidence_adequacy","reviewer_limitations","reviewer_rationale")
    if any(r[f].strip() for r in rows for f in fields): raise ValueError("review template is not blank")
    for rel in ("t170/api29-mi-a2-vault-copy.xml","t170/api35-atd-vault-copy.xml"):
        root=ET.parse(HERE/rel).getroot(); suites=[root] if root.tag=="testsuite" else root.findall("testsuite")
        if sum(int(s.attrib.get("tests","0")) for s in suites)!=1: raise ValueError(f"test count mismatch: {rel}")
        if any(int(s.attrib.get("failures","0")) or int(s.attrib.get("errors","0")) for s in suites): raise ValueError(f"JUnit failure: {rel}")
        cases=[c for s in suites for c in s.findall("testcase")]
        if len(cases)!=1 or cases[0].attrib.get("name")!="passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds": raise ValueError(f"wrong T170 test: {rel}")
    for rel in ("t170/api29-mi-a2-status.json","t170/api35-sharing-on-status.json"):
        data=json.loads((HERE/rel).read_text(encoding="utf-8-sig"))
        if (data.get("candidate"),data.get("tree"))!=(COMMIT,TREE): raise ValueError(f"T170 identity mismatch: {rel}")
        if "observer_expected_token" in (HERE/rel).read_text(encoding="utf-8-sig"): raise ValueError("raw correlation token retained")
    heap=json.loads((HERE/"t172/heap-evidence-manifest.json").read_text(encoding="utf-8-sig"))
    if heap["candidate"]!={"commit":COMMIT,"tree":TREE}: raise ValueError("T172 candidate mismatch")
    if len(heap["runs"])!=4 or sum(len(r["checkpoints"]) for r in heap["runs"])!=16: raise ValueError("T172 run/checkpoint count mismatch")
    with (HERE/"t172/heap-results.csv").open(encoding="utf-8-sig",newline="") as f: result=list(csv.DictReader(f))
    if len(result)!=16: raise ValueError("sanitized T172 checkpoint count mismatch")
    if any(int(r["target_strongly_rooted"]) for r in result if r["checkpoint"] in ("disposed","deleted","terminal")): raise ValueError("strong-rooted target recorded after cleanup")
    if binding.get("rawHprofsIncluded") is not False: raise ValueError("raw HPROFs should be excluded from transfer")
    print("PASS: file hashes, exact c90 binding, 2 blank reviewer rows, API 29/35 JUnit reports, sanitized 16-checkpoint heap evidence")
if __name__=="__main__": main()
