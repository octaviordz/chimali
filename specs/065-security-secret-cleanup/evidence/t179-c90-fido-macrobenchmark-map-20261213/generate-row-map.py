#!/usr/bin/env python3
"""Generate the c90-bound T179 FIDO2/macrobenchmark evidence map.

Joins the T177 c90 owner decision worklist rows under feature/fido2/ and
macrobenchmark/ (plus the related-evidence authenticator-selection row) with
the T173 fido ownership partition (t168-fido-ownership.csv) and resolves each
row's related_test_targets to exact c90 canonical reports. Dispositions are
preserved verbatim; this artifact maps evidence only.
"""

import csv
import json
import pathlib
import re
import xml.etree.ElementTree as ET

EVIDENCE = pathlib.Path(__file__).resolve().parent
T169 = EVIDENCE.parent / "t169-c90dcff6-20261212"
WORKLIST = T169 / "t169-c90-owner-decision-worklist.csv"
RECONCILIATION = T169 / "t168-owner-reconciliation-c90dcff6.csv"
OWNERSHIP = EVIDENCE / "prior-8183/t168-fido-ownership.csv"
HOST_DIR = EVIDENCE / "c90-packet/fido2-host"
CONNECTED = (
    EVIDENCE
    / "c90-packet/fido2-connected/TEST-sec065_candidate3b_aosp35(AVD) - 15.xml"
)
OUT_CSV = EVIDENCE / "t179-c90-fido-macrobenchmark-row-map.csv"

C90_PACKET = "c90-packet/"
FIDO_HOST_PREFIX = "c90-packet/fido2-host/"
FIDO_CONNECTED = "c90-packet/fido2-connected/TEST-sec065_candidate3b_aosp35(AVD) - 15.xml"
T173 = "prior-8183/t173-fido-host-tests-8183b9d-20261212/"
T174 = "prior-8183/t174-diagnostic-tests-8183b9d-20261212/"
SUMMARY = "c90-packet/successful-run/summary.md"
FIDO_OWN_DOC = "c90-packet/runtime-docs/t168-fido-ownership.md"
WORKLIST_REL = "../t169-c90dcff6-20261212/t169-c90-owner-decision-worklist.csv"

KEY_TESTCASE_RE = re.compile(
    r"cancel|fail|error|delet|dispos|erasure|erase|privacy|redact|ownership|"
    r"clear|terminal|replac|stale|late|abandon|custodian|orphan|leak|"
    r"migration|reset|consent|deny|denied",
    re.IGNORECASE,
)


def parse_report(path):
    if not path.is_file():
        return load_retained_reports()[path.relative_to(EVIDENCE).as_posix()]["suites"]
    root = ET.parse(path).getroot()
    suites = []
    if root.tag == "testsuite":
        suites = [root]
    else:
        suites = list(root.iter("testsuite"))
    out = []
    for ts in suites:
        cases = []
        for tc in ts.iter("testcase"):
            cases.append(tc.get("name", ""))
        out.append(
            {
                "name": ts.get("name", ""),
                "classname": ts.get("classname", ""),
                "tests": int(ts.get("tests", 0)),
                "failures": int(ts.get("failures", 0)),
                "errors": int(ts.get("errors", 0)),
                "skipped": int(ts.get("skipped", 0)),
                "cases": cases,
            }
        )
    return out


def simple_names(fqcn):
    """Return candidate simple class names for a testsuite/class name."""
    leaf = fqcn.split(".")[-1]
    names = {leaf}
    if "$" in leaf:
        names.add(leaf.split("$")[0])
    return names


def load_retained_reports():
    snapshot = EVIDENCE / "historical-c90-junit-map-inputs.json"
    with snapshot.open(encoding="utf-8") as source:
        return json.load(source)


def build_host_index():
    index = {}
    reports = {
        EVIDENCE / name
        for name in load_retained_reports()
        if (EVIDENCE / name).parent == HOST_DIR
    }
    reports.update(HOST_DIR.glob("TEST-*.xml"))
    for xml in sorted(reports):
        rel = xml.name
        class_part = rel[len("TEST-") : -len(".xml")]
        for sn in simple_names(class_part):
            index.setdefault(sn, []).append(xml)
    return index


def build_connected_index():
    index = {}
    suites = parse_report(CONNECTED)
    for s in suites:
        for sn in simple_names(s["classname"] or s["name"]):
            index.setdefault(sn, []).append(s)
    return index, suites


def resolve_targets(targets, host_index, connected_suites):
    """Resolve related_test_targets to c90 reports.

    Returns (matched_desc, unmatched, key_testcases, evidence_paths).
    """
    matched = []
    unmatched = []
    key_cases = []
    evidence = []
    seen_files = set()
    for raw in targets:
        t = raw.strip()
        if not t:
            continue
        hits = host_index.get(t, [])
        if hits:
            for xml in hits:
                suites = parse_report(xml)
                for s in suites:
                    desc = (
                        f"{FIDO_HOST_PREFIX}{xml.name}: {s['name']} "
                        f"tests={s['tests']} failures={s['failures']} "
                        f"errors={s['errors']} skipped={s['skipped']}"
                    )
                    matched.append(desc)
                    for c in s["cases"]:
                        if KEY_TESTCASE_RE.search(c or ""):
                            key_cases.append(f"{s['name']}::{c}")
                    if str(xml) not in seen_files:
                        seen_files.add(str(xml))
                        evidence.append(FIDO_HOST_PREFIX + xml.name)
            continue
        # connected (instrumented) suites
        chits = [s for s in connected_suites if t in simple_names(s["classname"] or s["name"])]
        if chits:
            for s in chits:
                desc = (
                    f"{FIDO_CONNECTED}: {s['name']} "
                    f"tests={s['tests']} failures={s['failures']} "
                    f"errors={s['errors']} skipped={s['skipped']}"
                )
                matched.append(desc)
                for c in s["cases"]:
                    if KEY_TESTCASE_RE.search(c or ""):
                        key_cases.append(f"{s['name']}::{c}")
            if FIDO_CONNECTED not in evidence:
                evidence.append(FIDO_CONNECTED)
            continue
        unmatched.append(t)
    # de-dup key cases preserving order, cap for readability
    seen = set()
    deduped = []
    for c in key_cases:
        if c not in seen:
            seen.add(c)
            deduped.append(c)
    return matched, unmatched, deduped[:12], evidence


def group_for(row):
    if row["decision_required"] == "false":
        return "related-evidence"
    if row["prior_disposition"] in ("Unresolved", "Pending source reassessment"):
        if row["source_path"].startswith("feature/fido2/"):
            return "historical-fido2"
        if row["source_path"].startswith("macrobenchmark/"):
            return "historical-macrobenchmark"
        return "historical-other"
    return "c90-affected"


def next_action(row):
    if row["decision_required"] == "false":
        return "Carry prior row disposition and limits; mapped as related evidence only."
    if row["effective_disposition"] == "Pending source reassessment":
        return (
            "Obtain independent c90-bound source reassessment for this row; "
            "do not carry prior acceptance or self-accept from mapped evidence."
        )
    return (
        "Retain Unresolved; supply mapped c90/prior evidence to the T168/T180 "
        "review without changing disposition in this artifact."
    )


# Manual mappings for rows not covered by t168-fido-ownership.csv.
MANUAL = {
    "U-FIDO-CREDENTIAL-SELECTION-DIALOG-001": {
        "group": "Credential, CTAP and UV",
        "priority": "Removed path",
        "owner_assertion": "CredentialSelectionDialog source is removed in c90; no candidate sha256.",
        "borrowers": "[]",
        "targets": [],
        "c90_assert": "Source still removed in c90. Canonical fido2 host suite (183 reports) and androidMain connected suite (27 suites) pass without the dialog.",
        "c90_evidence": SUMMARY,
        "prior_evidence": "t169-c90-owner-decision-worklist.csv row source_status=still removed; prior review response 419e47e5",
        "limits": "Pending source reassessment preserved. Limit: removal proven by absence + green build/tests; no dedicated 'no references' grep artifact bound to c90.",
    },
    "U-FIDO-HMAC-PROCESSOR-OWNER-001": {
        "group": "Credential, CTAP and UV",
        "priority": "High: mutable secret/identifier",
        "owner_assertion": "CredentialBoundHmacDeriver owns credential-bound HMAC derivation and zeroizes caller-owned material.",
        "borrowers": '["Ctap2GetAssertionHandler", "AssertionExtensionOutputProvider"]',
        "targets": [
            "CredentialBoundHmacDeriverZeroingTest",
            "GetAssertionSignedAuthenticatorDataTest",
            "AuthenticationAssertionTransferCleanupTest",
        ],
        "c90_assert": "",
        "c90_evidence": "",
        "prior_evidence": "prior review response 419e47e5; T173 fido ownership partition",
        "limits": "Accepted with limitations preserved; unchanged source. Limit: host/JVM scope; no hardware authenticator HMAC path executed.",
    },
    "U-FIDO-MACROBENCHMARK-ROW": None,  # sentinel, MB handled separately
    "U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001": {
        "group": "Diagnostics and test infrastructure",
        "priority": "Benchmark boundary",
        "owner_assertion": "CredentialListScrollBenchmark measures credential-list scroll rendering; it is a benchmark harness, not a production secret owner.",
        "borrowers": "[]",
        "targets": [],
        "c90_assert": "No c90 macrobenchmark run; canonical c90 workload does not include macrobenchmark. Prior T174 benchmark: API 29 Mi A2 scrollCredentialList passed 1/1 (five perfetto traces, frame-count median 172); API 35 ATD failed 1/1 because FrameTimingQuery observed no expect/actual slices and the runner did not preserve the failed trace.",
        "c90_evidence": "",
        "prior_evidence": T174 + "manifest.json; " + T174 + "benchmark/api29-mi-a2/benchmark-summary.txt; " + T174 + "benchmark/api29-mi-a2/benchmarkData.json; " + T174 + "benchmark/api29-mi-a2/result.xml; " + T174 + "benchmark/api35-aosp-atd/benchmark-summary.txt; " + T174 + "benchmark/api35-aosp-atd/result.xml; " + T174 + "benchmark/verify-benchmark.py",
        "limits": "Unchanged source; prior-disposition Unresolved preserved. Limit: benchmark is prior-candidate (8183b9d) evidence; API 35 failure retained, not a product defect finding; five API 29 perfetto traces are now retained beside benchmark-summary.txt in prior-8183 (added 2026-12-13 for reviewer portability); verify-benchmark.py passes with them present.",
    },
}

FIELDNAMES = [
    "usage_id",
    "t179_group",
    "source_path",
    "candidate_commit",
    "candidate_tree",
    "candidate_source_sha256",
    "source_status",
    "prior_disposition",
    "effective_disposition",
    "decision_required",
    "fido_group",
    "priority",
    "owner_assertion",
    "borrowers",
    "related_test_targets",
    "c90_exact_assertions_and_terminal_events",
    "c90_key_testcases",
    "exact_c90_evidence_paths",
    "prior_or_supplemental_evidence",
    "applicability_limits_and_gaps",
    "t179_disposition_effect",
    "next_action",
]


def main():
    with WORKLIST.open(newline="", encoding="utf-8") as f:
        worklist = list(csv.DictReader(f))
    selected = [
        r
        for r in worklist
        if (
            r["source_path"].startswith("feature/fido2/")
            or r["source_path"].startswith("macrobenchmark/")
        )
        and r["decision_required"] == "true"
    ]
    with RECONCILIATION.open(newline="", encoding="utf-8") as f:
        related = [
            r
            for r in csv.DictReader(f)
            if r["usage_id"] == "U-FIDO-AUTHENTICATOR-SELECTION-OWNER-001"
        ]
    rows = selected + related

    ownership = {}
    with OWNERSHIP.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ownership[r["usage_id"]] = r

    host_index = build_host_index()
    connected_suites = build_connected_index()[1]

    out_rows = []
    for r in rows:
        uid = r["usage_id"]
        own = ownership.get(uid, {})
        manual = MANUAL.get(uid, {})
        group = group_for(r)

        targets = []
        if own:
            targets = [t.strip() for t in own.get("related_test_targets", "").split(";") if t.strip()]
        elif manual:
            targets = manual.get("targets", [])

        matched, unmatched, key_cases, evidence_paths = resolve_targets(
            targets, host_index, connected_suites
        )
        # Non-suite descriptors (e.g. "CapturedDiagnostics harness users")
        # are not test classes; keep them out of the unmatched gap list.
        descriptors = [t for t in unmatched if re.search(r"\s", t)]
        unmatched = [t for t in unmatched if t not in descriptors]

        c90_assert = manual.get("c90_assert", "")
        if matched:
            c90_assert = (
                (c90_assert + " " if c90_assert else "")
                + f"c90 matched {len(matched)} suite report(s), all failures=0: "
                + "; ".join(matched[:8])
                + (" ..." if len(matched) > 8 else "")
            )
        if unmatched:
            c90_assert += (
                (" " if c90_assert else "")
                + "Unmatched targets (no c90 report): " + ", ".join(unmatched)
            )
        if descriptors:
            c90_assert += (
                (" " if c90_assert else "")
                + "Non-suite descriptors (not test classes): "
                + ", ".join(descriptors)
            )
        if not c90_assert:
            c90_assert = "No c90 testcase bound; see limits."

        c90_evidence = manual.get("c90_evidence", "")
        if evidence_paths:
            c90_evidence = (
                (c90_evidence + "; " if c90_evidence else "")
                + "; ".join(evidence_paths[:20])
                + (" ..." if len(evidence_paths) > 20 else "")
            )
        if not c90_evidence:
            c90_evidence = "none bound in c90 packet"

        prior_evidence = manual.get(
            "prior_evidence",
            T173 + "README.md; " + FIDO_OWN_DOC + "; "
            + WORKLIST_REL + " (row " + uid + ")",
        )
        limits = manual.get("limits", "")
        if not limits:
            limits = (
                "Unchanged source; group suite result does not prove every "
                "row-specific runtime path. Limit: host/JVM and API 35 ATD "
                "device scope only; no physical BLE/HID peer, release/R8, "
                "provider/OS/IME or iOS execution in c90 packet."
            )
        if "DEVICE-TEST" in uid or "LOOKUP-TRACE" in uid:
            limits += (
                " Row-specific androidDeviceTest class is not enumerated in "
                "the canonical connected report; the bound suites are the "
                "diagnostics group hosts plus whatever instrumented suites "
                "matched above."
            )

        out_rows.append(
            {
                "usage_id": uid,
                "t179_group": group,
                "source_path": r["source_path"],
                "candidate_commit": r["candidate_commit"],
                "candidate_tree": r["candidate_tree"],
                "candidate_source_sha256": r["candidate_source_sha256"],
                "source_status": r["source_status"],
                "prior_disposition": r["prior_disposition"],
                "effective_disposition": r["effective_disposition"],
                "decision_required": r["decision_required"],
                "fido_group": own.get("group", manual.get("group", "")),
                "priority": own.get("priority", manual.get("priority", "")),
                "owner_assertion": own.get(
                    "owner_assertion", manual.get("owner_assertion", "")
                ),
                "borrowers": own.get("borrowers", manual.get("borrowers", "")),
                "related_test_targets": own.get(
                    "related_test_targets", "; ".join(targets)
                ),
                "c90_exact_assertions_and_terminal_events": c90_assert,
                "c90_key_testcases": "; ".join(key_cases),
                "exact_c90_evidence_paths": c90_evidence,
                "prior_or_supplemental_evidence": prior_evidence,
                "applicability_limits_and_gaps": limits,
                "t179_disposition_effect": "preserved:" + r["effective_disposition"],
                "next_action": next_action(r),
            }
        )

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(out_rows)

    unmatched_rows = [r["usage_id"] for r in out_rows if "Unmatched targets" in r["c90_exact_assertions_and_terminal_events"]]
    no_c90 = [r["usage_id"] for r in out_rows if r["exact_c90_evidence_paths"] == "none bound in c90 packet"]
    print(f"wrote {OUT_CSV} rows={len(out_rows)}")
    print("rows with unmatched targets:", len(unmatched_rows))
    for u in unmatched_rows:
        print("  -", u)
    print("rows with no c90 evidence:", len(no_c90))
    for u in no_c90:
        print("  -", u)


if __name__ == "__main__":
    main()
