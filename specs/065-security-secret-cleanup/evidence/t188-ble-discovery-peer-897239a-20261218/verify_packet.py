import argparse, csv, hashlib, json, subprocess, sys
from pathlib import Path

EXPECTED_COMMIT = "897239ae0506e24270d73831433656299e7b2a46"
EXPECTED_TREE = "9a963dd28b52e6f5d1ca1aad656bb681686474c1"

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repository",required=True)
    args=ap.parse_args()
    packet=Path(__file__).resolve().parent
    repo=Path(args.repository).resolve()
    errors=[]
    candidate=json.loads((packet/"candidate.json").read_text(encoding="utf-8"))
    if candidate.get("commit") != EXPECTED_COMMIT: errors.append("candidate commit mismatch")
    if candidate.get("tree") != EXPECTED_TREE: errors.append("candidate tree mismatch")
    got=subprocess.check_output(["git","-C",str(repo),"rev-parse",EXPECTED_COMMIT],text=True).strip()
    tree=subprocess.check_output(["git","-C",str(repo),"rev-parse",EXPECTED_COMMIT+"^{tree}"],text=True).strip()
    if got != EXPECTED_COMMIT: errors.append("candidate commit unavailable")
    if tree != EXPECTED_TREE: errors.append("candidate Git tree mismatch")
    bindings=list(csv.DictReader((packet/"source-bindings.csv").open(encoding="utf-8-sig",newline="")))
    if len(bindings)!=5: errors.append(f"expected 5 source bindings, got {len(bindings)}")
    for row in bindings:
        rel=row["path"]
        snap=packet/"source"/rel
        if not snap.is_file(): errors.append(f"missing source snapshot: {rel}"); continue
        if sha(snap)!=row["sha256"].lower(): errors.append(f"snapshot digest mismatch: {rel}")
        blob=subprocess.check_output(["git","-C",str(repo),"rev-parse",f"{EXPECTED_COMMIT}:{rel}"],text=True).strip()
        data=subprocess.check_output(["git","-C",str(repo),"show",f"{EXPECTED_COMMIT}:{rel}"])
        if blob!=row["git_blob"]: errors.append(f"Git blob mismatch: {rel}")
        if hashlib.sha256(data).hexdigest()!=row["sha256"].lower(): errors.append(f"candidate source differs from snapshot: {rel}")
    expected_apk=candidate["apk_sha256"].lower()
    provenance=(packet/"apk-provenance.txt").read_text(encoding="utf-8")
    if expected_apk not in provenance.lower(): errors.append("APK digest missing from provenance")
    for name in ("advertiser-motorola-api33.txt","scanner-nokia-api31.txt"):
        report=(packet/name).read_text(encoding="utf-8")
        if "OK (1 test)" not in report: errors.append(f"final instrumentation pass missing: {name}")
    adv=(packet/"advertiser-logcat-final.txt").read_text(encoding="utf-8")
    scan=(packet/"scanner-logcat-markers.txt").read_text(encoding="utf-8")
    if "READY" not in adv or "STOPPING" not in adv or "started:" not in scan or "onScannerRegistered() - status=0" not in scan:
        errors.append("final advertiser/scanner overlap markers missing")
    post=(packet/"device-postflight.txt").read_text(encoding="utf-8")
    if post.count("test_package_path=")<2 or post.count("test_package_path=\n")<2:
        errors.append("postflight does not show both test packages absent")
    if "bluetooth_on=0" not in post: errors.append("Nokia Bluetooth original state not shown restored")
    manifest=packet/"SHA256SUMS.txt"
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if not line.strip(): continue
            digest, rel=line.split("  ",1)
            target=packet/rel
            if not target.is_file(): errors.append(f"manifest file missing: {rel}")
            elif sha(target)!=digest.lower(): errors.append(f"manifest digest mismatch: {rel}")
    else: errors.append("SHA256SUMS.txt missing")
    if errors:
        print("FAIL")
        for e in errors: print("-",e)
        return 1
    print(f"PASS: exact candidate/tree, {len(bindings)} source bindings, APK provenance, two final device reports, overlap markers, postflight cleanup and manifest verified")
    return 0
if __name__=="__main__": sys.exit(main())
