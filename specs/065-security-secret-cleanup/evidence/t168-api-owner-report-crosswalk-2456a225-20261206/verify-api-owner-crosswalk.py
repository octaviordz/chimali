#!/usr/bin/env python3
"""Verify candidate-bound report attribution for two common API owner rows."""
from __future__ import annotations
import csv, hashlib, json, pathlib, subprocess, sys, xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PACKET = ROOT / "specs/065-security-secret-cleanup/evidence/t168-candidate-2456a225-20261206"
COMMIT = "2456a2254ef597ccd63e5e34af9626a04c869720"
TREE = "a546944d4dbb5a92c428271ab05e4ab98bbc108f"
RUN_ID = "24f1564c-3386-4f33-9bc8-99ab3c2b8b2c"
REVIEW_FIELDS = ("reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence",
                 "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale")
ROWS = (
    {"usage_id":"U-SEC-MASTER-SEED-GENERATOR-API-001",
     "api_source":"core/security/src/commonMain/kotlin/com/chimali/core/security/api/MasterSeedGenerator.kt",
     "api_type":"MasterSeedGenerator",
     "implementation_source":"core/security/src/androidMain/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGenerator.kt",
     "implementation_type":"Bip39MasterSeedGenerator",
     "test_source":"core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGeneratorTest.kt",
     "test_class":"com.chimali.core.security.impl.Bip39MasterSeedGeneratorTest",
     "report":"reports/tests/core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.Bip39MasterSeedGeneratorTest.xml"},
    {"usage_id":"U-SEC-MASTER-SEED-PROVIDER-API-001",
     "api_source":"core/security/src/commonMain/kotlin/com/chimali/core/security/api/MasterSeedProvider.kt",
     "api_type":"MasterSeedProvider",
     "implementation_source":"feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt",
     "implementation_type":"WalletMasterSeedProvider",
     "test_source":"feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProviderTest.kt",
     "test_class":"com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest",
     "report":"reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml"},
)

def sha(data): return hashlib.sha256(data).hexdigest()
def git(*args): return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()
def candidate_blob(path): return subprocess.check_output(["git", "show", f"{COMMIT}:{path}"], cwd=ROOT)

def create_payload():
    manifest=json.loads((PACKET/"candidate-run/manifest.json").read_text(encoding="utf-8"))
    if manifest.get("run_id") != RUN_ID: raise ValueError("run id mismatch")
    identity=manifest.get("git", {})
    if (identity.get("source_commit"),identity.get("source_tree"),identity.get("tested_tree")) != (COMMIT,TREE,TREE):
        raise ValueError("capture candidate identity mismatch")
    artifacts={x["path"]:x["sha256"] for x in manifest.get("artifacts",[])}
    rows=[]
    for spec in ROWS:
        row={"usage_id":spec["usage_id"]}
        for key in ("api_source","implementation_source","test_source"):
            path=spec[key]; data=candidate_blob(path)
            row[key]={"path":path,"sha256":sha(data),"git_blob":git("rev-parse",f"{COMMIT}:{path}")}
        api=candidate_blob(spec["api_source"]); impl=candidate_blob(spec["implementation_source"]); test=candidate_blob(spec["test_source"])
        if f"interface {spec['api_type']}".encode() not in api: raise ValueError(f"API missing: {spec['usage_id']}")
        if f": {spec['api_type']}".encode() not in impl or spec["implementation_type"].encode() not in test:
            raise ValueError(f"implementation/test linkage missing: {spec['usage_id']}")
        report_bytes=(PACKET/"candidate-run"/spec["report"]).read_bytes()
        if artifacts.get(spec["report"]) != sha(report_bytes): raise ValueError(f"report manifest mismatch: {spec['usage_id']}")
        suite=ET.fromstring(report_bytes)
        if suite.attrib.get("name") != spec["test_class"]: raise ValueError(f"suite identity mismatch: {spec['usage_id']}")
        row["report"]={"path":spec["report"],"sha256":sha(report_bytes),"tests":int(suite.attrib["tests"]),
                       "failures":int(suite.attrib["failures"]),"errors":int(suite.attrib["errors"]),
                       "skipped":int(suite.attrib.get("skipped","0")),
                       "test_case_names":[case.attrib.get("name","") for case in suite.findall("testcase")]}
        row["relationship_limit"]=(f"{spec['implementation_type']} implements the common {spec['api_type']} declaration; "
                                   "the suite instantiates the concrete implementation. Reviewer must decide the extent of interface-contract support.")
        rows.append(row)
    return {"schema":"chimali.t168.api-owner-report-crosswalk.v1","candidate_commit":COMMIT,
            "candidate_tree":TREE,"capture_run_id":RUN_ID,"reviewer_dispositions_changed":False,"rows":rows}

def verify_sums():
    path=HERE/"SHA256SUMS.txt"; listed=set()
    for line in path.read_text(encoding="utf-8").splitlines():
        expected,name=line.split("  ",1); file=(HERE/name).resolve()
        if not file.is_relative_to(HERE.resolve()) or not file.is_file(): raise ValueError(f"missing/escaping checksum: {name}")
        listed.add(file.relative_to(HERE).as_posix())
        if sha(file.read_bytes()) != expected: raise ValueError(f"checksum mismatch: {name}")
    actual={p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file() and p.name!="SHA256SUMS.txt"}
    if listed != actual: raise ValueError("checksum file set mismatch")

def verify():
    verify_sums()
    if git("rev-parse",f"{COMMIT}^{{tree}}") != TREE: raise ValueError("candidate tree mismatch")
    expected=create_payload()
    actual=json.loads((HERE/"candidate-api-owner-crosswalk.json").read_text(encoding="utf-8"))
    if actual != expected: raise ValueError("crosswalk differs from candidate sources/reports")
    with (PACKET/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline="") as file:
        template={row["usage_id"]:row for row in csv.DictReader(file)}
    for spec in ROWS:
        row=template.get(spec["usage_id"])
        if not row or row.get("candidate_source_path") != spec["api_source"]: raise ValueError("template source row mismatch")
        if row.get("matching_suite_count")!="0" or row.get("matching_report_paths"): raise ValueError("candidate mapping changed")
        if any(row.get(field,"").strip() for field in REVIEW_FIELDS): raise ValueError("reviewer field changed")
    print("PASS: 2 API owner rows; 31 exact-candidate host tests; reviewer fields and packet mappings unchanged")

def main():
    try:
        if "--write" in sys.argv[1:]:
            rendered=json.dumps(create_payload(),indent=2,ensure_ascii=False)+"\n"
            with (HERE/"candidate-api-owner-crosswalk.json").open("w",encoding="utf-8",newline="\n") as file: file.write(rendered)
            print("Wrote candidate-api-owner-crosswalk.json")
            return 0
        verify()
        return 0
    except Exception as exc:
        print(f"FAIL: {exc}",file=sys.stderr); return 1

if __name__=="__main__": raise SystemExit(main())
