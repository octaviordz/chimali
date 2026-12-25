# Independent reviewer instructions

1. Verify the ZIP SHA-256 supplied by the implementation agent, then verify the ZIP CRC and every file listed in `SHA256SUMS.txt`. Preserve the packet unchanged.
2. Confirm the reviewer has not authored or materially implemented the relevant sink/test changes; disclose prior participation and conflicts. Prior review participation alone is not disqualifying under the owner’s current rule.
3. Check the exact HEAD/tree and source bindings in `source-bindings.csv`; compare the copied tracked inputs to the named Git blobs if the repository is available. Review the disclosed dirty-worktree delta and the untracked test inputs; do not describe this as a clean candidate build.
4. Review the test assertions, JUnit XML, captured Gradle output, device identity, APK digest record, trace configuration, raw trace, and filtered output. The instrumentation was constrained to the ASUS/API 35 device. The prior assumption-skipped run is not a failure or pass and is not the claimed result.
5. Complete `review-response-template.csv` with separate decisions and rationale for T181 technical behavior and T207 evidence/crosswalk adequacy. State accepted limitations and any missing proof. Keep the row unresolved until the response is independently hash-verified and reconciled.
6. Return the completed CSV, a concise rationale/disposition report, and a SHA-256 manifest. Do not modify this packet or infer T188, T181/T207 overall closure, production/release, integration, publication, or promotion acceptance.
