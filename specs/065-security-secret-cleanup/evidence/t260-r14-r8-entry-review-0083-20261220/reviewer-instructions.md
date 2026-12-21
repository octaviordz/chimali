# Reviewer instructions — exact 0083 release R8 entry evidence

Please review this focused supplemental package for `U-FIDO-PROGUARD-SECURITY-RELEASE-001` on candidate `0083f39dbed8e97ce46216a518c3b9829a1fa10d` / tree `8c2c7f96c1785a25970fbe778199ecb56476cfd0`.

## Verify integrity and provenance

1. Verify this packet’s SHA-256 manifest and ZIP CRC. Separately verify `../t260-r14-0083-release-test-signed-apks-20261220.zip` against its `.sha256` sidecar, then verify its CRC and enclosed APK manifest. Verify nested `r8-outputs.zip` and `r8-class-inputs.zip` CRCs/manifests.
2. Confirm candidate commit/tree and the five source Git blobs named in `provenance-and-findings.md`.
3. Run `python verify-r8-entry-packet.py --apk-archive ../t260-r14-0083-release-test-signed-apks-20261220.zip`. Confirm the successful clean build ran both app and Android-test R8 tasks, the APK hashes match the separate archive bytes, both signatures carry the same temporary local test certificate, and the Android test package targets `com.chimali`.
4. Confirm no password or private key is included. The output is release-configured and locally test-signed, not production-signed.

## Assess the bounded R8 claim

1. Independently check all 17 class entries in `r8-entry-applicability.csv` against the included resolved `bcprov-jdk18on:1.83` JAR. Confirm the effective R8 configuration, seeds and mapping retain each class under its original name and usage does not remove it.
2. Assess whether the serializer rule is correctly treated as not applicable: verify the exact-commit `git grep` source audit in `serializer-source-audit.txt` and confirm there are no matching R8 seed/mapping/usage outputs. The packet now includes the runtime/compile class JAR bytes and a clean compile-only reproduction log; verify both JAR hashes against the values recorded during the R8 build, then confirm there are no matching serializer entries. If you find an applicable type, identify its exact source/class and required evidence.
3. Decide whether this evidence supports acceptance with limitations of the **candidate-specific configured-entry preservation sub-scope**, and state exact limitations. The existing 0083 runtime acceptance remains limited to the five synthetic-sentinel tests; this build assembled APKs but ran no tests.
4. State separately whether the evidence changes the full T181 row or T207 underlying row. The packet does not inspect DEX or establish Android Log call-site removal. Keep DEX zero/26 and 17-class results disputed/report-only, and keep T181/T207 unresolved unless the applicable full criterion is independently satisfied.

Do not invoke any DEX tool, DEX-invoking verifier, parser or substitute. No approval-only route or network-denied runner has been established. Do not infer telemetry attribution, genuine platform-provider replacement, production signing, release readiness, integration, publication, promotion or task closure.

Complete `review-response-template.csv` with a candidate-bound disposition, reviewer identity/role, independence and conflict disclosure, date, rationale, accepted scope, limitations, and separate effects on the full T181 row, underlying T207 row and T260. Include a SHA-256 manifest for the completed response artifacts. Keep the packet-owned identifiers unchanged. Preserve previous packets and decisions.
