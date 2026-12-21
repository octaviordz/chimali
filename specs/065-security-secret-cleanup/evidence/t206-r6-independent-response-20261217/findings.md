# Chimali Feature 065 | R6 independent review

R. B. | Independent security reviewer | 2026-12-17

I did not author or participate in the relevant implementation, remediation or tests. I am independent of their authors. I know of no other conflict. This statement covers the available session history and the owner’s cross-session confirmation. My prior R5 participation is disclosed per decision. Under the current rule all five qualify for formal independent review subject to implementation-agent verification.

All ZIP digests, sidecars, CRCs, manifest digests and entries matched. Git confirmed each commit and tree. The supplied verifiers passed. I inspected retained evidence without running new workloads. No clean checkout claim. Each decision applies only to its own candidate. No clipboard decision, historical changes, closure, production, release, hosted integration, publication or promotion authorization.

## T248 | t206-r5-technical-followup-review-a221f970-20261217.zip

Commit a221f970f60c568bbf46b35ce3bb38351773e84f  
Tree 0b3ef4530e17c46d3f169801951a92052416a578  
ZIP SHA-256 237b935fa17c3ace5761e72abbcdc47fa1ab724ebfe7cecf59f40d53d5c2c914  
Manifest SHA-256 1e72a765f736ceaeab75506b5aaa37f45c528b9ff3430fc52b2b69265c204b4e

17/17 entries. verify_manifest.py and verify_candidate.ps1 verified seven snapshots and three XML reports. Host results and local-ci-no-fix-final.log predate the commit in a dirty checkout. Source matches Git. The physical corpus was not run. Additional Git check of FidoBleReconnectStressDeviceTest.kt confirms six singleton arrays and clear().

### T181 / USAGE-U-FIDO-MLDSA-CROSS-ENGINE-RESOURCE-001

**Accepted with limitations**

I previously reviewed this row in R5 at 5e1a51dc.

PostQuantumCryptoTest.kt 175–305,365–374 and XML 15/15. The fixture still checks the pinned public digest, valid signature and both negative controls. Decodes are now inside try with nullable owners. A second-decode failure leaves the retained first array zero. Changed message and publicData temporaries have finally blocks and retained-reference zero checks under verifier and digest exceptions. The original borrowed message stays intact. The same finally paths cover success and the altered signature is cleared separately.

Success cleanup follows from source, without retained-reference assertions on every normal exit. Only test-owned arrays. Immutable JSON, intermediate parser objects, provider internals, key destruction and physical erasure are outside scope.

**Follow-up** — None for the bounded fixture claim.

### T188 / USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001

**Rejected**

I previously reviewed this row in R5 at 5e1a51dc.

FidoBlePhysicalCorpusClientDeviceTest.kt 80–91,127–132 obtains PhysicalCorpusVectors before privileged permission adoption and before the try that calls vectors.clear(). If adoption throws, all six initialized singleton arrays can remain live without that cleanup. The separate reconnect test teardown does not run for this client. The original fragment issue is fixed. Lines 183–246 use forEachAndClear for whole lists, wipe polled responses and drain notifications. OwnedByteArrayCleanupTest 1/1 confirms all three originals zero after failure at index zero. FidoBleLifecycleTest 18/18 includes fake packet and notification teardown.

The remaining defect is a synthetic fixture setup path. The host helper test does not exercise permission failure or real GATT. No authenticated physical corpus, late callback race, stack, provider or OS copy evidence.

**Follow-up** — Acquire vectors only after permission setup inside the protected region, or guard them immediately and separately guard permission release. Inject setup failure and verify no corpus was acquired or all six retained arrays are zero. Retain the first-fragment regression.

### T188 / USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001

**Accepted with limitations**

I previously reviewed this row in R5 at 5e1a51dc.

FidoBleLifecycleTest.kt 308–331,391–428,567–683 and XML 18/18. Disconnect clears active address and reaches Idle. A late previous-peer callback leaves the successor device and address current. Bluetooth unavailable clears the address, supplies a fixed recovery message and emits a nonempty captured diagnostic without either injected marker.

Mock GATT and lifecycle behavior only. Some tests explicitly disconnect the session owner. This candidate does not establish generic state redaction, universal sink safety, heap removal or physical pairing and reconnect.

**Follow-up** — None for these transitions. Broader claims require real peer callbacks and sink capture on the candidate in question.

## T249 | t181-home-request-observer-compose-2da866a-20261217.zip

Commit 2da866a8d65947f6431cc996828a408eca129718  
Tree 2806dd6184c2769d788df527f4c4d64a43dd46c2  
ZIP SHA-256 b44937e28aa91fac2d7c7f177650f765bf7c62e410cb6534245f2d38957370d5  
Manifest SHA-256 87660e2cffe9e9a88f51e610630e20f8fa0e7f29136aa013c75a4c68d815f1a1

8/8 entries. verify_packet.py verified four snapshots. validation-results.md records compilation only for the device suite. Candidate LifecycleClearedState.kt resets observed state in finally when collection stops.

### T181 / USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER

**Unresolved**

I reviewed the related T188 observer scope in R5, distinct from this T181 row.

Fido2HomeEventObserverLifecycleTest.kt seeds both flows, expects registration first, then cancels and removes registration before authentication. A second test replaces registration while stopped and cancels the original after resume. PendingRequestNavigationTracker uses active checks, referential identity and guarded completion. Fido2HomeScreen.kt 467–499 uses two lifecycle collectors. The first resume wait checks registrations >= 1 when it was already one. That check can pass before replay. The second test counts calls without confirming which handle was claimed.

Compilation and local checks only. ADB could not start or connect on 5038 or 5037. No instrumentation result. Cancellation exercises completion handlers but does not prove normal completion or a still-published completed handle. Prior tracker tests do not exercise Compose replay.

**Follow-up** — Yes, require both focused tests passing on API 35 before acceptance. Establish a replay barrier such as observed unsubscribe/resubscribe followed by Compose idle before exact counts. Keep a stable tracker as in the ViewModel, verify the replacement remains claimed after old completion, and check a completed handle cannot navigate on replay. Retain candidate-bound XML, device identity and logcat. Bind any changed test to its actual revision.

## T250 | t188-connected-host-transport-b1cded2-20261217.zip

Commit b1cded2d8976bfdf0e3d50299f869352059122f6  
Tree 1184fbb1a4a0899936b17f6b998759713de4803f  
ZIP SHA-256 bb07a8fc70455e81f3bed6f96d1f8027c6c8ecb73ee6d4c722a3b5091b9eab81  
Manifest SHA-256 b5edec9520af6eb78b308e4851cdd3a50be6dbfc65319c7e93d41953ec8857c0

7/7 entries. verify_packet.py confirmed two snapshots and the retained post-commit host report. validation-results.md discloses unrelated worktree changes.

### T188 / USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001

**Accepted with limitations**

I previously reviewed this row in R5 at 5e1a51dc.

Fido2Transport.kt 26–46 returns fixed Connecting, Connected and Error labels. ProcessTransportSelectionTest.kt 536–580 and XML 19/19 verify the first and replacement device by reference, the error marker retained only in the typed message versus fixed formatting, and Idle after disconnect from Error. The current value loses the previous device.

Connecting formatting is source-only. This sequence does not directly disconnect from Connected. Typed properties and earlier snapshots remain accessible. No proof of heap clearing, explicit logging safety, real Bluetooth callbacks or optimized release behavior.

**Follow-up** — None for fixed formatting and synthetic current state. For broader assurance exercise physical peer replacement and direct disconnect with real callbacks, capture final runtime sinks with markers and check the production-signed optimized build for release claims.

