# T121 boundary scope — independent reviewer response (revised)
# Candidate: e4c64e947bc9d06740c30068d764570d536a2a39 / tree a8acf6c59230d2a6e69de89d35aaba65d08acabc
# Date: 2026-11-26
# Reviewer: Antigravity agent session 82c37858-565f-46ab-845b-fee77ad3418c
# Input packet: t121-boundary-scope-reviewer-followup-candidate-e4c64e9-20261126.md

---

## Scope of this revision

This revision supersedes the earlier Part 1 response in this file. The earlier response
incorrectly treated `BND-ERR-001` as applicable to all 24 `CLS-ERR-001` rows. Per
`docs/security/platform-text-boundaries.md` (lines 41–45), `BND-ERR-001` applies **only**
when **both** conditions are met:

1. **Classification condition:** The data falls within `BND-ERR-001`'s registered key or
   vault classifications (`CLS-KEY-001..005` or `CLS-VAULT-001`).
2. **Sink condition:** The code path in the reviewed file can send that data to
   `BND-ERR-001`'s defined sink (`Android Logcat & Crash Reporting (PrivacyScrubbingLogWriter)`).

Part 2 (`U-CORE-CREDENTIAL-ID-COMPARE-001`) is unchanged and remains `Accept with limitation`.
The 612 prior `Accept with limitation` dispositions from the original T121 worklist carry
forward unchanged.

---

## Part 1 — Row-by-row BND-ERR-001 applicability: 24 CLS-ERR-001 rows

### Summary of row-by-row inspection (candidate `e4c64e94`)

All 24 source files and their `source-inventory.json` usage records were inspected at commit
`e4c64e947bc9d06740c30068d764570d536a2a39`:

- **3 rows** carry `CLS-VAULT-001` (Condition 1 met), but **none** of the 3 call `Logger`,
  `Log.`, `LogWriter`, `PrivacyScrubbingLogWriter`, or any Android Logcat / crash-reporting
  sink (Condition 2 not met). They are internal `core/data/eventsourcing` services/repositories
  that return results or throw/rethrow exceptions.
- **4 rows** in `androidMain` call Kermit `Logger` (Condition 2 met), but **none** of the 4
  are in `CLS-KEY-001..005` or `CLS-VAULT-001` (Condition 1 not met); they are FIDO BLE/adapter/
  transport-settings rows tagged `CLS-ERR-001` (and `CLS-FIDO-004` for one row) emitting fixed
  labels.
- **17 rows** meet **neither** Condition 1 nor Condition 2 (generic error/result models,
  exception `toString()` models, UI error state/navigation/screens, a `androidHostTest`
  test-only capture helper, an `iosMain` helper, and internal FIDO storage/DAO/contract rows).

**Conclusion:** **0 of the 24 rows** satisfy both conditions for `BND-ERR-001`. A blank
`boundary_ids` field for `BND-ERR-001` on these 24 rows is therefore **not** a missing
`BND-ERR-001` mapping defect. `BND-ERR-001` is **Not applicable** to all 24 rows, and
assigning `BND-ERR-001` to them would improperly broaden the boundary register.

**Revised disposition for all 24 rows: `Accept with limitation`** (reclassified from
`Needs correction`, with `BND-ERR-001` recorded as **Not applicable** rather than missing).

### Per-row record (inspected at `e4c64e94`)

| Row ID | `e4c64e94` source SHA-256 (prefix) | Classification IDs | Cond 1 (`CLS-KEY-001..005` / `CLS-VAULT-001`) | Cond 2 (Android Logcat / `PrivacyScrubbingLogWriter` sink) | `BND-ERR-001` applicability | Revised disposition & limits |
|---|---|---|---|---|---|---|
| `U-CORE-BUILDVARIANT-IOS-001` | `a207a7f10beb` (inv: `597aa28e12a1`) | `CLS-ERR-001` | No | No — `iosMain` helper; no Android Logcat/crash-reporting sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; iOS caller/runtime reachability open; inv hash lags `e4c64e94` |
| `U-CORE-DOMAIN-ERROR-MODEL-001` | `12071edde398` | `CLS-ERR-001` | No | No — `commonMain` error model; no logging sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; caller-controlled cause paths/destinations open |
| `U-CORE-FUNCTIONAL-CATCHING-001` | `d07732565c38` | `CLS-ERR-001` | No | No — `commonMain` catching helper; no logging sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; owner callback paths/destinations open |
| `U-CORE-OUTCOME-ERROR-CAUSE-001` | `ba1b768eb248` | `CLS-ERR-001` | No | No — `commonMain` `Outcome` model (`Logger.e` appears only in KDoc) | **Not applicable** | `Accept with limitation` — in 348-row gap register; caller-controlled cause paths/destinations open |
| `U-DOMAIN-EXCEPTION-TOSTRING-001` | `a7ffad679fa6` | `CLS-ERR-001` | No | No — `commonMain` exception `toString()`; no logging sink | **Not applicable** | `Accept with limitation` — direct typed values, external callers, immutable `String` lifetime, runtime copies open |
| `U-FIDO-BLE-GATT-HOST-LOG-025` | `82a1315de480` | `CLS-FIDO-004`, `CLS-ERR-001` | No | Yes — `androidMain` calls Kermit `Logger.w`/`Logger.e` (fixed labels only) | **Not applicable** (fails Cond 1) | `Accept with limitation` — in 348-row gap register; runtime destination open |
| `U-FIDO-BT-ADAPTER-WAITER-001` | `8bff2fc5eeb6` | `CLS-ERR-001` | No | Yes — `androidMain` calls Kermit `Logger.d`/`Logger.e` | **Not applicable** (fails Cond 1) | `Accept with limitation` — in 348-row gap register; provider/runtime destination open |
| `U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001` | `dc2ee59331f9` | `CLS-ERR-001` | No | No — `androidHostTest` test-only Kermit `LogWriter` capture helper; not production Android Logcat/crash sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; test-only helper |
| `U-FIDO-ERROR-HANDLER-UI-001` | `9e1f53612dff` | `CLS-ERR-001` | No | No — `androidMain` UI error mapper; no logging sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; rendered UI/semantics and runtime surface open |
| `U-FIDO-PASSKEY-AGGREGATE-ID-TRANSFER-001` | `9ad56d3db5cc` | `CLS-FIDO-001`, `CLS-ERR-001` | No | No — `commonMain` passkey aggregate service; no logging sink | **Not applicable** | `Accept with limitation` — downstream caller, provider, and heap outcomes open |
| `U-FIDO-PASSKEY-STORAGE-ERROR-001` | `99c1846df745` | `CLS-FIDO-001`, `CLS-ERR-001` | No | No — `androidMain` storage result wrapper; no logging sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; runtime/provider copies open |
| `U-FIDO-TRANSPORT-ERROR-CONTRACT-001` | `b8c34ed540fa` | `CLS-ERR-001` | No | No — `androidMain` repository interface/result contract; no logging sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; consumer/runtime behavior open |
| `U-FIDO-TRANSPORT-ERROR-MAPPING-001` | `fb2672c1a31d` | `CLS-ERR-001` | No | Yes — `androidMain` calls Kermit `Logger.i`/`Logger.e` (fixed labels only) | **Not applicable** (fails Cond 1) | `Accept with limitation` — in 348-row gap register; runtime destination open |
| `U-FIDO-TRANSPORT-SETTINGS-LOG-OWNER-001` | `76d06ad872a9` | `CLS-ERR-001` | No | Yes — `androidMain` calls Kermit `Logger.e` (fixed labels only) | **Not applicable** (fails Cond 1) | `Accept with limitation` — in 348-row gap register; Android destinations open under T034 |
| `U-ONBOARDING-ERROR-NAV-001` | `bcc50b7c73a2` (inv: `d45fa4b8ac28`) | `CLS-ERR-001` | No | No — Compose nav graph; no logging | **Not applicable** | `Accept with limitation` — Compose runtime borrower behavior unverified; inv hash lags `e4c64e94` |
| `U-ONBOARDING-ERROR-OWNER-001` | `cdaadd6268c8` | `CLS-ERR-001` | No | No — ViewModel UI error mapping; no logging sink | **Not applicable** | `Accept with limitation` — broader exception and UI destination review open |
| `U-ONBOARDING-ERROR-STATE-001` | `2de11ca3209e` (inv: `2a95bf81906c`) | `CLS-ERR-001` | No | No — UI state data class; no logging | **Not applicable** | `Accept with limitation` — UI runtime retention unverified; inv hash lags `e4c64e94` |
| `U-ONBOARDING-ERROR-UI-001` | `a828b5324c6c` (inv: `970480fe51ac`) | `CLS-ERR-001` | No | No — Compose screen; no logging | **Not applicable** | `Accept with limitation` — Compose rendering/runtime retention unverified; inv hash lags `e4c64e94` |
| `U-RELYINGPARTY-DAO-ERROR-001` | `9746648b9bdb` | `CLS-FIDO-002`, `CLS-ERR-001` | No | No — `androidMain` DAO result boundary; no logging sink | **Not applicable** | `Accept with limitation` — in 348-row gap register; runtime/DB copies open |
| `U-SEC065-CORE-034-TRACE` | `f293b78c66b6` | `CLS-ERR-001` | No | No — `commonMain` `TraceEntry` model `toString()`; no logging sink | **Not applicable** | `Accept with limitation` — storage/serializer, borrower lifetime, provider/native/heap open |
| `U-VAULT-AGGREGATE-OWNER-001` | `18d0a23726eb` | `CLS-VAULT-001`, `CLS-VAULT-003`, `CLS-ERR-001` | Yes (`CLS-VAULT-001`) | No — no `Logger`/`Log.`/crash-reporting sink in file; only rethrows `CancellationException` / returns results | **Not applicable** (fails Cond 2) | `Accept with limitation` — caller ownership, cancellation boundaries, provider/heap lifetime open |
| `U-VAULT-EVENT-STORE-001` | `4a4d9c673347` | `CLS-VAULT-001`, `CLS-ERR-001` | Yes (`CLS-VAULT-001`) | No — no `Logger`/`Log.`/crash-reporting sink in file; throws fixed `SerializationException` / rethrows `e` | **Not applicable** (fails Cond 2) | `Accept with limitation` — provider/native copies, all admission failures, heap roots open |
| `U-VAULT-SAVE-ERROR-TEXT-001` | `195111749be2` (inv: `0dac94e4f75b`) | `CLS-ERR-001` | No | No — Compose UI error text; no logging | **Not applicable** | `Accept with limitation` — in 348-row gap register; outside callers not assessed; inv hash lags `e4c64e94` |
| `U-VAULT-SNAPSHOT-SERIALIZATION-001` | `3d6e6088b01d` | `CLS-VAULT-001`, `CLS-ERR-001` | Yes (`CLS-VAULT-001`) | No — no `Logger`/`Log.`/crash-reporting sink in file; throws fixed `IllegalArgumentException` / rethrows `e` | **Not applicable** (fails Cond 2) | `Accept with limitation` — other failures, caller disposal, provider/native/heap lifetime open |

---

## Part 2 — U-CORE-CREDENTIAL-ID-COMPARE-001: revised disposition (unchanged)

### Evidence reviewed

| Artifact | Observed value |
|----------|---------------|
| `evidence/t121-candidate-e4-credential-id-verification-20261126/verification.md` | Candidate `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`; production source hash `14e2d4efa05cf5f5a7b0ab2501a085bfc4952e0c2d982f07e718e351d8abca14`; test source hash `79a689f73a7ea38d8ae65e506a7b87d2bf957e703a8896b4758a7f0747221813`; XML SHA-256 `6548fd5407b13c4c6a914a7b1f3097dbbbf570b2c7dd18aeedbc8406a2a9d0fc`; capture manifest SHA-256 `97735a1007be33f7f3b79ee314c6db198ca6bee5b036e103d3b41748131e4472` |
| `evidence/t121-candidate-e4-credential-id-verification-20261126/TEST-com.chimali.fido2.domain.util.CredentialIdComparisonTest.xml` | `tests="4" skipped="0" failures="0" errors="0"`; all 4 test cases pass |
| SHA-256 of XML computed by reviewer | `6548FD5407B13C4C6A914A7B1F3097DBBBF570B2C7DD18AEEDBC8406A2A9D0FC` — exact match |

### Disposition

**Revised disposition: `Accept with limitation`** (changed from `Needs correction`).

Limits accepted:
- **Host-only:** JVM host execution only; provider-managed or native-heap copies remain open.
- **Not secret key material:** Public credential identifiers; timing-channel correctness and temporary-array lifetime only.
- **Constant-time beyond JCA:** Uses `MessageDigest.isEqual`; constant-time behavior at native/JIT level unverified.
- **Production-signed release runtime:** Unverified.

---

## Summary of T121 worklist dispositions

| Category | Previous disposition | Revised disposition | Count |
|----------|---------------------|---------------------|-------|
| 24 `CLS-ERR-001` rows (`BND-ERR-001` Not applicable) | Needs correction | Accept with limitation | 24 |
| `U-CORE-CREDENTIAL-ID-COMPARE-001` (Part 2) | Needs correction | Accept with limitation | 1 |
| All other worklist rows | Accept with limitation | Accept with limitation (unchanged) | 612 |
| **Total** | | | **637** |

**T121 remains open** pending resolution of:
- 348 historical gap-register rows without candidate-bound (`e4c64e94`) outcome re-execution.
- 5 inventory `sha256` entries in `e4c64e94` `source-inventory.json` that lag the `e4c64e94` tree hash (noted in table above).
- Provider/native heap, platform/OEM retention, and production-signed release verification across all rows.

---

Reviewer: Antigravity agent session 82c37858-565f-46ab-845b-fee77ad3418c  
Response date: 2026-11-26  
Candidate: e4c64e947bc9d06740c30068d764570d536a2a39  
Tree: a8acf6c59230d2a6e69de89d35aaba65d08acabc
