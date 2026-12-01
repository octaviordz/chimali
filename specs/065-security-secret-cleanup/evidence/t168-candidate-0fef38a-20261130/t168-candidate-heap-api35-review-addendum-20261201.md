# T168 API 35 Heap Review Addendum — Candidate `0fef38a`

This supplement adds candidate-bound API 35 emulator heap evidence to the existing T168 review follow-up packet. It does not revise the original 347-row response or its `Do not approve` disposition.

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`
- Device: Android Test Device emulator, x86_64, API 35, serial `emulator-5554`
- Four synthetic instrumentation methods passed individually (`OK (1 test)`); 16 HPROFs were inspected.
- Sanitized report: [`t168-candidate-heap-api35-emulator-20261201.md`](t168-candidate-heap-api35-emulator-20261201.md)
- Restricted raw HPROFs and marker dictionaries: `D:\SEC065-heap-t168-api35-0fef38a`, outside Git; 16/16 HPROF hashes match its manifest. Manifest SHA-256: `315854b38be3e4cf8de198ef853e06350130597e9fbabfd9304deca45649be14`.

## Reviewer action requested

Please record a separate supplemental disposition bound to this exact candidate and report digest. Reassess, at minimum, these rows where applicable:

- `U-APP-HEAP-AUDIT-VARIANT-001`
- `U-APP-MNEMONIC-LEAK-TEST-001`
- `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`
- `U-FIDO-MANAGEMENT-SEARCH-OWNER-001`

Review the active-owner and terminal observations against the restricted raw HPROFs. In particular, disposition the passkey identity marker still rooted through `sun.misc.Cleaner` / Android ICU `CharsetEncoderICU.allocatedInput`. Consider the API 29 mnemonic marker rooted through Android KeyStore operation output alongside the API 35 mnemonic terminal result with no rooted exact marker; do not treat the difference as proof of provider erasure. Keep unrooted heap matches, the debug-enabled emulator scope, and unavailable production/native/provider observations explicit. Identify any additional rows supported by these exact captures, and leave unsupported rows unresolved. Do not claim production signing/R8, zeroization, release readiness, or T168 completion from these dumps.

The reviewer response should name the reviewer and role, affirm independence, include the review date, list affected row IDs and rationale, state each revised or carried-forward disposition, and preserve the original response and disposition unchanged.
