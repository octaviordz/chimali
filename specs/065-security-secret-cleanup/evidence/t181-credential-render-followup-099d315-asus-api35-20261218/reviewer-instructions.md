# Independent reviewer instructions — T252 follow-up

1. Verify the ZIP SHA-256, ZIP CRC and every entry in `SHA256SUMS.txt`; preserve the packet unchanged.
2. Disclose authorship/material contribution to the candidate/test, prior participation and any actual conflict. Prior review participation alone is allowed under the owner's current rule.
3. Confirm candidate `099d315f36e85ce55b224a3b1ffa3fe527c065b9` / tree `5c0af14c44650e96a485fffaed195b3f8bb08163`, the source blob mappings, dirty-worktree delta, and two untracked build inputs.
4. Review the exact semantic assertions in `inputs/CredentialListRenderBoundaryDeviceTest.kt`, the production `CredentialItem` source, JUnit XML, Gradle transcript, filtered test log, frame artifact, device identity, and matching local/installed APK SHA-256 values.
5. Return separate T181 technical and T207 evidence/crosswalk dispositions for `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001`, with rationale, evidence references and accepted limitations. The prior candidate's T181 Unresolved and T207 Accepted-with-limitations outcomes remain historical and candidate-specific.
6. Do not infer release, production, hosted integration, publication, promotion or broader task closure.

Response template: `review-response-template.csv`. Preserve the immutable row/candidate fields and provide completed response artifacts plus their SHA-256 manifest.
