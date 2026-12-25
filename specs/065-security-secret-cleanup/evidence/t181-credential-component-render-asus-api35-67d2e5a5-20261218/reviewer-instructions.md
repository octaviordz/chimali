# Independent reviewer instructions

1. Verify the ZIP SHA-256 supplied by the implementation agent, ZIP CRC and every entry in `SHA256SUMS.txt`. Preserve the packet unchanged.
2. Disclose whether you authored or materially contributed to the relevant implementation or tests, any prior review participation, and actual conflicts.
3. Check the exact candidate commit/tree and compare source bindings with the named Git blobs when the repository is available. Review the untracked test inputs and disclosed dirty-worktree source delta; do not label this a clean-checkout run.
4. Review `CredentialComponents.kt`, `CredentialListScreen.kt`, the synthetic data and cleanup in `CredentialListRenderBoundaryDeviceTest.kt`, APK digest record, device fingerprint, JUnit XML and Gradle transcript. Decide whether the assertions support the specific T181 identity-render row or merely prove a limited visible-marker/scroll path.
5. Complete `review-response-template.csv` with separate T181 and T207 decisions, rationale and accepted limits. Keep the row Unresolved until the response and its hashes are verified.
6. Return the completed CSV, a concise disposition report and SHA-256 manifest. Do not infer other row decisions, T188 closure, production/release acceptance, hosted integration, publication or promotion.
