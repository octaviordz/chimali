# T260 provider-state revision 3

T. A. | AI security reviewer | 2026-12-19

I did not author or implement the candidate, test or verifier. I previously reviewed the db78f38c predecessor and related T260 work. The owner confirmed cross-session independence. No other known conflict; eligibility is subject to intake verification.

Candidate d882912acb6f17c1087a077d70295b99257259bc / tree f11f6c41f553c0c8b466cca0477d0a065eac9ad8. Test blob 854501bc6cd513473623a7c116e4781c689eeedd and source SHA-256 eeea25eec7bf808a9244205f5fab5761e10b59aef0c4cf9780fe3ca53613a7ab.

Disposition Unresolved pending authorized instrumentation. The branch-marker source design is acceptable with limitations. The reviewer did not execute the test.

## Marker and source delta

The sole candidate source delta splits the former sentinel conditional into absence and already-target-provider branches, labels both, labels the other existing-provider case, reads the pre-loader provider class, and prints a marker before ensureRegistered. The exact Git diff matches the included patch. Snapshot capture, lock, finally cleanup, restore and all fault-injection methods remain unchanged by the source delta. Four @Test methods are present.

The marker reports the branch the test selected and a class name at the subsequent registry lookup, assuming no competing mutation between reads and loader execution and successful log capture. An existing-provider label does not by itself prove platform provenance. A platform and bundled class can have the same name under different classloaders, and an arbitrary third-party provider could also occupy BC. Corroborate origin/classloader with runtime environment or expand the test evidence before asserting platform replacement. Marker precedes ensureRegistered, so its presence alone does not prove the loader succeeded; require the named passing JUnit result and restoration outcomes.

## Isolation

Filtering to one test class avoids concurrent instrumentation test classes but does not guarantee process isolation from app services, startup code, background threads or separate processes affecting global state. A private ReentrantLock coordinates only this class. Use a dedicated test process with no concurrent provider-mutating participants and record the setup. Source assertions detect some interference but are not a complete concurrency guarantee.

## Evidence and remaining limits

The forced offline compile records :app:compileShrunkDebugAndroidTestKotlin executed, BUILD SUCCESSFUL, 156 tasks executed and exit code zero. It is compile-only. Four exact-candidate cases require execution, candidate-bound JUnit XML, device identity, installed artifact and signing provenance, marker and logcat before runtime acceptance. Debug-signed or diagnostic-only artifacts do not themselves satisfy the stated production-equivalent gate. Synthetic arrays are explicitly cleared after assignment; no provider, key, heap or native zeroization is established.

Archive SHA-256 32a0b5ef9254fff1c4294a84b0eeef8a39399020489b0f2f254f819eb75ce025 matched request and sidecar. CRC and eight manifest entries passed; manifest SHA-256 8a054511ccf71e87bb2eb9d0ca5b2b3c00001863bebda396b6b1c2e6acdbecb9. Supplied verifier passed using a temporary Git-object view with HEAD set to the candidate. It verified candidate/tree/parent/blob, diff, compile log, both preserved ZIPs and manifest. No source files, packet inputs or historical records were modified.

T260 remains Unresolved. DEX discrepancy and approval, telemetry attribution, T181/T207 and production, release, integration and task closure are separate. No DEX or runtime tool was executed.

T. A. | Typed reviewer attribution | 2026-12-19
