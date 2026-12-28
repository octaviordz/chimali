# Decision basis and scope separation

## Current row status

The R12 candidate-aware records leave the row `Unresolved` in both registers:

- T181 `latest_disposition=Unresolved`; ledger SHA-256 `6ab497ea4ec9300b4a289b3bc922f4e3d9fab5012b8595b23c8afb0a501bfe36`.
- T207 `current_disposition=Unresolved`, `current_disposition_after_overlay=Unresolved`; ledger SHA-256 `51ac8b68614630d3436c08ad38fee34119cca36d614965d0cf9c163a55a665e9`.

The existing R8 packet is `t181-production-r8-evidence-6bc58586-r2-20261219.zip` (SHA-256 `ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`); its extracted source folder has a 15-entry manifest (SHA-256 `fb2e3b0f655068f1bb08e811425e9061a90c016532523d53784a2443c96fa345`). It contains release build/configuration excerpts, selected mapping and usage excerpts, three release DEX files, artifact hashes and a verifier script. That script calls `dexdump`; this follow-up's verifier will not execute it.

The current mapping rationale states:

- T181: rule source identifies serializer and Bouncy Castle reflective entry points; host logging tests do not exercise release R8; no signed production-equivalent release execution establishes the selected runtime paths.
- T207: static keep rules and diagnostic/minified tests do not establish full production release cryptographic entry points; the mapping must remain scoped to retained static evidence.

The source candidate includes `CredentialCryptoProviderTest.kt` (blob `3d081bcffc2985f4e6b220f14b908a3dc4768f6a`). Existing plan says it exercises provider `KeyFactory`, `KeyPairGenerator`, and `Signature` operations for synthetic EC, Ed25519 and ML-DSA-65 keys and messages; it does not prove it executed against a production-signed release APK or that the global `Security` registry uses the app provider.

## Why the latest response does not close these two rows

T. A.'s verified three-scope response records:

- A: source/isolation/compile review on candidate `47361726` — Accepted with limitations.
- B: a local-key release-variant run of `ProductionProviderRegistrationTest` on `47361726` — Accepted with limitations.
- C: DEX discrepancy/telemetry review on candidate `6bc58586` — Unresolved.

Those decisions are preserved in `evidence/t260-three-scope-review-response-20261219/`. A/B do not bind to the 6bc58586 row. C did not record separate T181 technical and T207 mapping dispositions, and it did not reconcile the DEX counts. The new response template therefore asks for two fresh, explicit row decisions without transferring prior dispositions.

## Hash-only intake verifier

`verify_request.py` validates the existing R8 archive digest, CRC, sidecar, archive manifest and extracted folder manifest; checks candidate/tree/parent and source Git blobs; and confirms the current T181/T207 row statuses and pinned ledger hashes. It does not execute `dexdump`, a DEX parser, a build or a device test.
