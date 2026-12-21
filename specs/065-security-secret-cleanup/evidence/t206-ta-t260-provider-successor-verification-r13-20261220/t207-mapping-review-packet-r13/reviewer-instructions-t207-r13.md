# Independent reviewer instructions — T207 R13 mapping correction

## Review request

Independently assess whether the additive R13 T207 mapping records accurately and completely distinguish evidence for `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` on the historical candidate `6bc58586` and active candidate `0083f39d`. Return one candidate-specific disposition for each row in `review-response-template-t207-r13.csv`, with rationale, limitations, evidence references, reviewer identity/role/date and an authorship/conflicts statement.

The R13 records do not change the existing Unresolved status. The 0083 runtime result was separately accepted with limitations by T. A.; this request is for the T207 mapping correction, not another runtime execution. No decision transfers between candidates or registers.

## Verify before review

1. Verify this directory's `SHA256SUMS.txt` and the enclosing ZIP SHA-256/CRC if using the transfer archive.
2. Verify `TA-t260-provider-successor-review-20261219.zip` (expected SHA-256 `58c842d1ee92307ab9ba5a8ffbfe9642da03e3ca3fe1e163ec2328f9cb3bd7f3`) and the included response manifest.
3. The implementation-agent intake verification is recorded in `verification-and-reconciliation-r13.md`; it checked the exact six response IDs, CSV column order, candidate/tree bindings, complete reviewer fields and the 45-file successor packet. If you have the repository checkout, rerun its `verify_r13.py` and the included candidate-packet verifier. If you do not have the referenced 0083 packet, request that immutable archive before deciding.
4. Review `t207-mapping-crosswalk-r13.csv` against the cited evidence and keep the earlier R12 ledgers and sealed candidate packets unchanged.

## Candidate-specific questions

### Historical 6bc58586 / tree eee83212

- Does the mapping separately identify the retained static keep-rule/R8 evidence, the original all-DEX zero observation, the later report-only 26-invoke result, the report-only 17-provider/service subset, and the failed exact-candidate 3/4 runtime attempt?
- Are the 0-versus-26 counts and the 17-class zero result still clearly marked disputed/unverified rather than reconciled?
- Does the record make clear that the provider identity assertion failed before ML-DSA and that the proposed startup-race cause is plausible but not proven?
- Does the record avoid transferring the 0083 result to 6bc?

### Active 0083f39d / tree 8c2c7f96

- Does the mapping bind the exact successor source blobs, release-configured/R8 app and test APK provenance, installed readbacks and 5/5 Nokia API 31 result to 0083?
- Does it state that the observed provider branch was `synthetic-sentinel:bc-absent`, and avoid claiming a real platform-provider origin/classloader result?
- Does it explicitly leave DEX-call counts unverified for 0083 and prevent transfer of 6bc's DEX observations?
- Does it keep telemetry sender/payload Unverified and distinguish this mapping row from the T181 technical disposition?

## Supported-platform and scope decision

The repository plan states Android API 28+ and `gradle/libs.versions.toml` sets `android-minSdk` to 28. `docs/trd.md` §7.1 ties API 28 to Bluetooth HID; §9.4 requires real-device/platform-provider integration evidence in the context of the Local Android Credential Manager service. Separately, `app/src/androidTest/kotlin/com/chimali/ProductionAppProcessRestartTest.kt` asserts P-256 verification uses a non-BC platform `Signature` provider. Please determine whether those requirements extend to `BouncyCastleLoader` replacing the genuine preinstalled JCA/BC provider, or whether the 0083 synthetic-sentinel result remains a valid narrower claim with the limitation explicit. Cite exact wording and explain scope. If real JCA/BC behavior is required, specify the minimum candidate-bound test and how it can observe the platform BC provider before Chimali startup replaces it. The 0083 narrow runtime claim has already been independently Accepted with limitations; this request concerns its exact mapping and the boundary of that claim.

Do not run DEX tools, parsers, packet DEX verifiers or substitute code. The approval request is prepared but not submitted/approved, no approval-only intake route is currently available in this session, and egress-denial evidence is absent. Do not infer DEX or telemetry resolution, T181 acceptance, T260 closure, production/release acceptance, hosted integration, publication or promotion.

## Response format

Return the completed two-row CSV without changing packet-owned columns, a rationale/limitations note, and a SHA-256 manifest. Preserve the original response and all earlier evidence. Report whether you independently reran any workload (none is requested).
