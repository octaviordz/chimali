# T252 | USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001

Reviewed by T. A. | Independent security reviewer (AI) | 2026-12-18

Commit 099d315f36e85ce55b224a3b1ffa3fe527c065b9  
Tree 5c0af14c44650e96a485fffaed195b3f8bb08163

I did not author or materially implement the candidate or tests. I rely on the owner’s cross-session confirmation and available history. No known conflict. Eligible under the current rule subject to verification. I reviewed the earlier T252 candidate 67d2e5a5 and related T188 evidence. I requested stronger assertions. I reassessed both registers separately.

- T181 — Accepted with limitations
- T207 — Accepted with limitations

## T181 technical assessment

CredentialListRenderBoundaryDeviceTest.kt supplies 120 records with a common time base and index offsets. Exact username and RP matchers are conjoined on one node. CredentialComponents.kt converts both through toBoundaryString. Distinct user ID and display-name controls are absent for 000. The negative check excludes one known cross-pair. It does not inject corrupt data or test a general rejection policy.

After six upward swipes the test targets credential-username-060 with rp-060.render.example via performScrollToNode, checks 000 absent, then restores 000 and checks 060 absent. This supports the bounded semantics finding. It does not isolate the effect of swipes alone or directly check displayed bounds. Add assertIsDisplayed at each destination if claiming actual viewport visibility.

## T207 evidence mapping

The committed test and five production inputs match Git. Both extra device tests are absent from the candidate and hash-bound separately. The tracked delta comments on Fido2DatabaseCleanup.kt. The ASUS AI2302 API 35 arm64 run is identified in device files and test-result.xml. The final run passed 1/1 with no skips, errors or failures. The earlier exploratory timeout receives no credit. gradle-run.txt, device-logcat.txt and frame-count.txt agree on the successful run. The latter two record 312 callbacks and both target pairs. These callbacks are not a frame-rate benchmark.

Local APK recomputation, apk-provenance.txt and installed-test-apk-hash.txt agree on 2a2eaff3d24b6654b2408ded2a65dd7da284241c1877144ed369652ce609f7ea. The installed copy was not independently retrieved. No further evidence required for this limited mapping.

## Verification

Input ZIP SHA-256 6a48ef5045e3f573657904a2e4276fc89d45441703f50bd9d3440453d778e067 matched the sidecar. CRC, all 36 payload hashes, source bindings, candidate tree, supplied verifier and response fields passed. Manifest SHA-256 a960d8ce172d0a501061a9783996df5a23312e9d68a3784031ba35593a69c868. Reviewed retained execution only. No new workload, heap, native, provider or OS assurance. Keep previous records intact and reconcile only after response verification. No transfer to T251, other rows or candidates, overall closure, release, production, hosted integration, publication or promotion.
