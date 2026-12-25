# Independent reviewer instructions — T188 startup-warning R8 row

Please review this exact candidate-specific row:

```text
Register: T188
Row:      USAGE-U-APP-PROGUARD-STARTUP-LOG-047-001
Candidate: 8c8dddd564f032ef61031989234a6e0c58d6c09c
Tree:      391f12006850df34403c5d6e980af4f2251a96dc
Parent:    099d315f36e85ce55b224a3b1ffa3fe527c065b9
```

Before review, run `verify_packet.py --repository <checkout>` and verify `SHA256SUMS.txt`; verify the ZIP CRC. Inspect the source snapshots, exact candidate bindings, `diagnosticRelease` JUnit report, bounded Logcat capture, R8 rule and relevant mapping excerpt.

Assess whether this evidence supports the narrow claim that the configured diagnostic R8 build retains the fixed startup warning method and that its direct Logcat path omits a synthetic denied-permission key. State whether the direct-helper test is sufficient for this row or whether actual Activity startup/permission-callback evidence is needed.

Return reviewer identity/role, independence from implementation and test authors, date, exact candidate/tree, disposition (`Accepted`, `Accepted with limitations`, or `Unresolved`), rationale, evidence examined and limitations. Include a SHA-256 manifest for the response. Keep the prior d16 T168 disposition and historical evidence unchanged. Do not grant production signing/R8, release, hosted-integration or overall T188 acceptance.
