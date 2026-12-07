#!/usr/bin/env python3
"""Fail-closed integrity checks for the transferable 237200a T168 review packet."""
import csv, hashlib, json, pathlib, subprocess, sys
P=pathlib.Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    errors=[]
    sums=P/"SHA256SUMS.txt"
    if not sums.is_file(): errors.append("SHA256SUMS.txt missing")
    listed=set()
    if sums.is_file():
        for line in sums.read_text(encoding="utf-8").splitlines():
            try: expected,rel=line.split("  ",1)
            except ValueError: errors.append("malformed checksum line"); continue
            path=(P/rel).resolve()
            if not path.is_relative_to(P.resolve()) or not path.is_file(): errors.append(f"missing/escaping {rel}"); continue
            listed.add(path.relative_to(P).as_posix())
            if sha(path)!=expected: errors.append(f"checksum mismatch {rel}")
        actual={p.relative_to(P).as_posix() for p in P.rglob("*") if p.is_file() and p!=sums}
        if listed!=actual: errors.append(f"manifest file set differs: listed={len(listed)} actual={len(actual)}")
    summary=json.loads((P/"packet-summary.json").read_text(encoding="utf-8"))
    manifest_path=P/"candidate-run/manifest.json"
    manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
    decision=json.loads((P/"canonical-comparison/decision.json").read_text(encoding="utf-8"))
    inv=json.loads((P/"t168-candidate-source-inventory.json").read_text(encoding="utf-8"))
    proof=json.loads((P/"candidate-run/removed-module-proof.json").read_text(encoding="utf-8"))
    if manifest.get("run_id")!=summary["capture_run_id"] or manifest.get("purpose")!="Candidate": errors.append("capture identity/purpose mismatch")
    if manifest.get("git",{}).get("source_commit")!=summary["candidate_commit"] or manifest.get("git",{}).get("source_tree")!=summary["candidate_tree"]: errors.append("capture candidate identity mismatch")
    if manifest.get("git",{}).get("target_commit")!=summary["target_commit"]: errors.append("capture target mismatch")
    if inv.get("commit")!=summary["candidate_commit"] or inv.get("tree")!=summary["candidate_tree"]: errors.append("source inventory identity mismatch")
    if proof.get("candidate_commit")!=summary["candidate_commit"] or proof.get("candidate_tree")!=summary["candidate_tree"]: errors.append("removed-module proof candidate mismatch")
    if proof.get("target_original_commit")!=summary["target_commit"] or proof.get("target_original_tree")!=summary["target_original_tree"]: errors.append("removed-module proof original target mismatch")
    if decision.get("run_id")!=summary["capture_run_id"] or decision.get("manifest_digest")!=sha(manifest_path): errors.append("decision not bound to candidate manifest")
    if decision.get("decision_type")!="TransformedTargetComparisonOnly" or decision.get("comparison_result")!="Passed" or decision.get("promotion_eligible") is not False: errors.append("comparison-only decision state mismatch")
    rows=list(csv.DictReader((P/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline="")))
    fields=("reviewer_assertion_adequacy","reviewer_runtime_applicability_and_evidence","reviewer_heap_applicability_and_evidence","reviewer_disposition","reviewer_rationale")
    supplemental_fields=("supplemental_evidence_paths","supplemental_evidence_sha256")
    if not set(supplemental_fields).issubset(rows[0] if rows else {}): errors.append("supplemental evidence mapping columns missing")
    if len(rows)!=348: errors.append(f"expected 348 reviewer rows; got {len(rows)}")
    if len({r["usage_id"] for r in rows})!=len(rows): errors.append("duplicate usage_id")
    if any(r[f].strip() for r in rows for f in fields): errors.append("reviewer-owned cells must be blank")
    for row in rows:
        paths=[x.strip() for x in row["matching_report_paths"].split("|") if x.strip()]
        hashes=[x.strip() for x in row["matching_report_sha256"].split("|") if x.strip()]
        if len(paths)!=len(hashes): errors.append(f"{row['usage_id']}: report path/hash count differs")
        for rel,digest in zip(paths,hashes):
            f=(P/"candidate-run"/rel).resolve()
            if not f.is_relative_to((P/"candidate-run").resolve()) or not f.is_file() or sha(f)!=digest: errors.append(f"{row['usage_id']}: candidate report missing/hash mismatch {rel}")
        supp_paths=[x.strip() for x in row.get("supplemental_evidence_paths","").split("|") if x.strip()]
        supp_hashes=[x.strip() for x in row.get("supplemental_evidence_sha256","").split("|") if x.strip()]
        if len(supp_paths)!=len(supp_hashes): errors.append(f"{row['usage_id']}: supplemental path/hash count differs")
        for rel,digest in zip(supp_paths,supp_hashes):
            f=(P/rel).resolve()
            if not f.is_relative_to(P.resolve()) or not f.is_file() or sha(f)!=digest: errors.append(f"{row['usage_id']}: supplemental evidence missing/hash mismatch {rel}")
    exact_local= P/"runtime-supplements"/"local-profile-lifecycle-api29-api35-237200a-20261207"/"evidence-manifest.json"
    if not exact_local.is_file(): errors.append("exact-candidate local profile supplement manifest missing")
    else:
        local=json.loads(exact_local.read_text(encoding="utf-8-sig"))
        if local.get("candidate",{}).get("commit")!=summary["candidate_commit"] or local.get("candidate",{}).get("tree")!=summary["candidate_tree"] or local.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("local profile supplement is not bound to current candidate")
        check=subprocess.run([sys.executable,str(exact_local.parent/"verify-evidence.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate local profile verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_heap=P/"runtime-supplements"/"heap-vaultviewmodel-delete-237200a-20261207"/"evidence-manifest.json"
    if not exact_heap.is_file(): errors.append("exact-candidate vault deletion heap manifest missing")
    else:
        heap=json.loads(exact_heap.read_text(encoding="utf-8-sig"))
        if heap.get("candidateCommit")!=summary["candidate_commit"] or heap.get("candidateTree")!=summary["candidate_tree"] or heap.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("vault deletion heap supplement is not bound to current candidate")
        if set(heap.get("usageIds",[]))!={"U-VAULT-ITEM-MUTABLE-OWNER-001","U-VAULT-LIST-STATE-OWNER-001","U-VAULT-REPOSITORY-READ-OWNER-001"}: errors.append("vault deletion heap supplement usage IDs differ")
        check=subprocess.run([sys.executable,str(exact_heap.parent/"verify-heap-evidence.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate vault deletion heap verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_diag=P/"runtime-supplements"/"diagnosticrelease-vault-wiring-237200a-20261207"/"evidence-manifest.json"
    if not exact_diag.is_file(): errors.append("exact-candidate diagnosticRelease wiring supplement manifest missing")
    else:
        diag=json.loads(exact_diag.read_text(encoding="utf-8-sig"))
        if diag.get("candidate",{}).get("commit")!=summary["candidate_commit"] or diag.get("candidate",{}).get("tree")!=summary["candidate_tree"] or diag.get("candidate",{}).get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("diagnosticRelease supplement is not bound to current candidate")
        if set(diag.get("scope",{}).get("usageIds",[]))!={"U-APP-DIAGNOSTIC-VAULT-R8-001","U-APP-CLIPBOARD-DI-001"}: errors.append("diagnosticRelease supplement usage IDs differ")
        check=subprocess.run([sys.executable,str(exact_diag.parent/"verify-evidence.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate diagnosticRelease verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_mnemonic=P/"runtime-supplements"/"heap-mnemonic-owner-237200a-20261207"/"evidence-manifest.json"
    if not exact_mnemonic.is_file(): errors.append("exact-candidate mnemonic heap supplement manifest missing")
    else:
        mnemonic=json.loads(exact_mnemonic.read_text(encoding="utf-8-sig"))
        if mnemonic.get("candidateCommit")!=summary["candidate_commit"] or mnemonic.get("candidateTree")!=summary["candidate_tree"] or mnemonic.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("mnemonic heap supplement is not bound to current candidate")
        if mnemonic.get("usageIds")!=["U-APP-MNEMONIC-LEAK-TEST-001"]: errors.append("mnemonic heap supplement usage ID differs")
        check=subprocess.run([sys.executable,str(exact_mnemonic.parent/"verify-mnemonic-heap.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate mnemonic heap verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_passkey=P/"runtime-supplements"/"heap-passkey-owner-237200a-20261207"/"evidence-manifest.json"
    if not exact_passkey.is_file(): errors.append("exact-candidate passkey identity heap manifest missing")
    else:
        passkey=json.loads(exact_passkey.read_text(encoding="utf-8-sig"))
        if passkey.get("candidateCommit")!=summary["candidate_commit"] or passkey.get("candidateTree")!=summary["candidate_tree"] or passkey.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("passkey heap supplement is not bound to current candidate")
        if passkey.get("usageIds")!=["U-APP-MNEMONIC-LEAK-TEST-001"]: errors.append("passkey heap supplement usage ID differs")
        check=subprocess.run([sys.executable,str(exact_passkey.parent/"verify-passkey-heap.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate passkey heap verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_clip=P/"runtime-supplements"/"clipboard-interruption-api29-api35-237200a-20261207"/"clipboard-evidence-manifest.json"
    if not exact_clip.is_file(): errors.append("exact-candidate clipboard interruption manifest missing")
    else:
        clip=json.loads(exact_clip.read_text(encoding="utf-8"))
        if clip.get("candidate",{}).get("commit")!=summary["candidate_commit"] or clip.get("candidate",{}).get("tree")!=summary["candidate_tree"]: errors.append("clipboard interruption supplement candidate mismatch")
        if clip.get("canonicalCapture",{}).get("runId")!=summary["capture_run_id"]: errors.append("clipboard interruption supplement capture mismatch")
        check=subprocess.run([sys.executable,str(exact_clip.parent/"verify-clipboard-interruption.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate clipboard verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_hmac=P/"reviewer-navigation"/"hmac-secret-boundary-237200a-20261207"/"evidence-map.json"
    if not exact_hmac.is_file(): errors.append("exact-candidate HMAC/CTAP boundary map missing")
    else:
        hmac_map=json.loads(exact_hmac.read_text(encoding="utf-8-sig"))
        if (hmac_map.get("candidateCommit"),hmac_map.get("candidateTree"),hmac_map.get("captureRunId"))!=(summary["candidate_commit"],summary["candidate_tree"],summary["capture_run_id"]): errors.append("HMAC/CTAP map candidate mismatch")
        check=subprocess.run([sys.executable,str(exact_hmac.parent/"verify-hmac-secret-boundary.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate HMAC/CTAP verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_restart=P/"runtime-supplements"/"app-process-restart-api29-api35-237200a-20261207"/"evidence-manifest.json"
    if not exact_restart.is_file(): errors.append("exact-candidate app process-restart manifest missing")
    else:
        restart=json.loads(exact_restart.read_text(encoding="utf-8-sig"))
        if restart.get("candidateCommit")!=summary["candidate_commit"] or restart.get("candidateTree")!=summary["candidate_tree"] or restart.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("app process-restart supplement candidate mismatch")
        check=subprocess.run([sys.executable,str(exact_restart.parent/"verify-evidence.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate app process-restart verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_bc=P/"runtime-supplements"/"bouncycastle-provider-diagnosticrelease-api35-237200a-20261207"/"evidence-manifest.json"
    if not exact_bc.is_file(): errors.append("exact-candidate BouncyCastle diagnosticRelease manifest missing")
    else:
        bc=json.loads(exact_bc.read_text(encoding="utf-8-sig"))
        if bc.get("candidateCommit")!=summary["candidate_commit"] or bc.get("candidateTree")!=summary["candidate_tree"] or bc.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("BouncyCastle diagnosticRelease candidate mismatch")
        check=subprocess.run([sys.executable,str(exact_bc.parent/"verify-evidence.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate BouncyCastle verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    exact_overlay=P/"runtime-supplements"/"app-shell-overlay-api29-api35-237200a-20261207"/"evidence-manifest.json"
    if not exact_overlay.is_file(): errors.append("exact-candidate app shell overlay manifest missing")
    else:
        overlay=json.loads(exact_overlay.read_text(encoding="utf-8-sig"))
        if overlay.get("candidateCommit")!=summary["candidate_commit"] or overlay.get("candidateTree")!=summary["candidate_tree"] or overlay.get("canonicalCaptureRunId")!=summary["capture_run_id"]: errors.append("app shell overlay supplement candidate mismatch")
        check=subprocess.run([sys.executable,str(exact_overlay.parent/"verify-evidence.py")],capture_output=True,text=True)
        if check.returncode: errors.append("exact-candidate app shell overlay verifier failed: "+(check.stderr.strip() or check.stdout.strip()))
    for folder,manifest_name in (("heap-vaultviewmodel-delete-d16d1526-20261207","heap-evidence-manifest.json"),("clipboard-interruption-api29-api35-d16d1526-20261207","clipboard-evidence-manifest.json")):
        manifest_file=P/"runtime-supplements"/folder/manifest_name
        if not manifest_file.is_file(): errors.append(f"runtime supplement manifest missing: {folder}"); continue
        supplement=json.loads(manifest_file.read_text(encoding="utf-8"))
        exact_binding=(supplement.get("candidateCommit")==summary["candidate_commit"] and supplement.get("candidateTree")==summary["candidate_tree"] and supplement.get("canonicalCaptureRunId")==summary["capture_run_id"])
        prior=summary.get("additional_runtime_evidence",{})
        historical_binding=(supplement.get("candidateCommit")==prior.get("evidence_candidate_commit") and supplement.get("candidateTree")==prior.get("evidence_candidate_tree") and supplement.get("canonicalCaptureRunId")==prior.get("evidence_capture_run_id") and str(prior.get("status","")).startswith("Prior-candidate-only"))
        if not exact_binding and not historical_binding: errors.append(f"runtime supplement identity is neither current nor declared historical: {folder}")
        if folder.startswith("heap-"):
            if len(supplement.get("runs",[]))!=2: errors.append("heap supplement must contain two device runs")
            for run in supplement.get("runs",[]):
                if run.get("instrumentation")!="1 passed, 0 failed/errors/skipped" or len(run.get("hprofFiles",[]))!=4: errors.append(f"heap run incomplete: {run.get('runId')}")
                if len(run.get("checkpointAnalysis",{}))!=4: errors.append(f"heap checkpoints incomplete: {run.get('runId')}")
                for cp,record in run.get("checkpointAnalysis",{}).items():
                    artifact=(manifest_file.parent/record["path"]).resolve()
                    if not artifact.is_relative_to(manifest_file.parent.resolve()) or not artifact.is_file() or sha(artifact)!=record["sha256"]: errors.append(f"heap analysis hash/path mismatch: {run.get('runId')} {cp}")
                    elif record.get("positiveControlRooted")!=2 or (cp=="active" and record.get("targetRooted")!=1) or (cp in ("deleted","terminal") and record.get("targetRooted")!=0): errors.append(f"heap interpretation mismatch: {run.get('runId')} {cp}")
                report=manifest_file.parent/run["junitReport"]["path"]
                if not report.is_file() or sha(report)!=run["junitReport"]["sha256"]: errors.append(f"heap JUnit report mismatch: {run.get('runId')}")
        else:
            if len(supplement.get("runs",[]))!=4: errors.append("clipboard supplement must contain four device/case runs")
            for run in supplement.get("runs",[]):
                rec=(manifest_file.parent/run["sanitizedRecord"]["path"]).resolve()
                if not rec.is_relative_to(manifest_file.parent.resolve()) or not rec.is_file() or sha(rec)!=run["sanitizedRecord"]["sha256"]: errors.append(f"clipboard sanitized receipt mismatch: {run.get('runId')}")
                if run.get("observation",{}).get("classification")!="marker-match" or run.get("cleanup",{}).get("verifiedStatus")!="verified-absent-after-clear-request": errors.append(f"clipboard observation/cleanup mismatch: {run.get('runId')}")
    expected_links={
        "U-APP-MNEMONIC-LEAK-TEST-001":"heap","U-VAULT-ITEM-MUTABLE-OWNER-001":"heap","U-VAULT-LIST-STATE-OWNER-001":"heap","U-VAULT-REPOSITORY-READ-OWNER-001":"heap",
        "U-CLIP-OBS-HOST-CTRL-027":"clipboard","U-CLIP-OBSERVER-ACTIVITY-001":"clipboard","U-CLIP-OBSERVER-ISOLATION-TEST-001":"clipboard","U-CLIP-TARGET-AUDIT-ACTIVITY-001":"clipboard","U-SEC-MASTER-SEED-PROVIDER-API-001":"master-seed-provider-api","U-APP-SESSION-TRIM-001":"app-session-trim-api29-api35","U-APP-CLIPBOARD-DI-001":"app-clipboard-di-api29-api35","U-APP-DIAGNOSTIC-VAULT-R8-001":"diagnosticrelease-vault-wiring-237200a","U-FIDO-LOCAL-PROFILE-DB-TEST-001":"local-profile-lifecycle-api29-api35","U-PREF-PROTO-SEED-001":"user-preferences-proto-audit","U-APP-PROCESS-RESTART-TEST-001":"app-process-restart-api29-api35","U-APP-SHELL-OVERLAY-001":"app-shell-overlay-api29-api35","U-APP-SHELL-OVERLAY-TEST-001":"app-shell-overlay-api29-api35","U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001":"bouncycastle-provider-diagnosticrelease"}
    for row in rows:
        refs=row.get("supplemental_evidence_paths","")
        expected=expected_links.get(row["usage_id"])
        required_token = {"heap":"heap-vaultviewmodel-delete","clipboard":"clipboard-interruption"}.get(expected, expected)
        if expected and (not refs or required_token not in refs): errors.append(f"expected supplemental evidence not linked: {row['usage_id']}")
        if row["usage_id"] in {"U-VAULT-ITEM-MUTABLE-OWNER-001","U-VAULT-LIST-STATE-OWNER-001","U-VAULT-REPOSITORY-READ-OWNER-001"} and "heap-vaultviewmodel-delete-237200a-20261207" not in refs: errors.append(f"exact-candidate heap evidence not linked: {row['usage_id']}")
        if row["usage_id"]=="U-APP-MNEMONIC-LEAK-TEST-001" and "heap-mnemonic-owner-237200a-20261207" not in refs: errors.append("exact-candidate mnemonic heap evidence not linked")
        if row["usage_id"] in {"U-CLIP-OBS-HOST-CTRL-027","U-CLIP-OBSERVER-ACTIVITY-001","U-CLIP-OBSERVER-ISOLATION-TEST-001","U-CLIP-TARGET-AUDIT-ACTIVITY-001"} and "clipboard-interruption-api29-api35-237200a-20261207" not in refs: errors.append("exact-candidate clipboard evidence not linked: "+row["usage_id"])
        if row["usage_id"] in {"U-APP-DIAGNOSTIC-VAULT-R8-001","U-APP-CLIPBOARD-DI-001"} and "diagnosticrelease-vault-wiring-237200a-20261207" not in refs: errors.append(f"exact-candidate diagnosticRelease evidence not linked: {row['usage_id']}")
        if row["usage_id"]=="U-CLIP-ERROR-001":
            emap=P/"reviewer-navigation"/"clipboard-error"/"evidence-map.json"
            if not emap.is_file(): errors.append("ClipboardError source/report map missing")
            else:
                mapping=json.loads(emap.read_text(encoding="utf-8"))
                if (mapping.get("candidateCommit"),mapping.get("candidateTree"),mapping.get("captureRunId"))!=(summary["candidate_commit"],summary["candidate_tree"],summary["capture_run_id"]): errors.append("ClipboardError map candidate identity mismatch")
                if mapping.get("testSourcePath") not in row["matching_test_source_paths"].split("|") or mapping.get("testSourceSha256") not in row["matching_test_source_path_sha256"].split("|"): errors.append("ClipboardError test-source mapping mismatch")
                if mapping.get("testReportPath") not in row["matching_report_paths"].split("|") or mapping.get("testReportSha256") not in row["matching_report_sha256"].split("|"): errors.append("ClipboardError report mapping mismatch")
                if mapping.get("testCase")!="clipboardErrorsDiscardCallerAndPlatformDetails()" or mapping.get("counters")!={"tests":1,"failures":0,"errors":0,"skipped":0}: errors.append("ClipboardError test evidence scope/counters mismatch")
        if not expected and refs: errors.append(f"unexpected supplemental evidence link: {row['usage_id']}")
    if errors:
        print("\n".join(errors)); return 1
    print(f"PASS: {len(listed)} packet files hash-verified; candidate/run/tree and transformed comparison bind; 348 rows unique with 5 reviewer fields blank; candidate capture, exact-candidate clipboard/process-restart/app-shell/BouncyCastle diagnosticRelease/HMAC boundary evidence, and historical supplement mappings verify; historical dispositions do not transfer.")
    return 0
if __name__=="__main__": sys.exit(main())
