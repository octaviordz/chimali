# T168 API 35 Heap Review Addendum — Candidate `0fef38a`

This supplement adds candidate-bound API 35 emulator heap evidence to the existing T168 review follow-up packet. It does not revise the original 347-row response or its `Do not approve` disposition.

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`
- Device: Android Test Device emulator, x86_64, API 35, serial `emulator-5554`
- Four synthetic instrumentation methods passed individually (`OK (1 test)`); 16 HPROFs were inspected.
- Sanitized report: [`t168-candidate-heap-api35-emulator-20261201.md`](t168-candidate-heap-api35-emulator-20261201.md), SHA-256 `1359f86120bfa5e9a24726e8857eb14e744580eefc66818509d51eec18883437`
- Corrected analysis: [`t168-candidate-0fef38a-api35-reference-aware-heap-correction-20261201.md`](t168-candidate-0fef38a-api35-reference-aware-heap-correction-20261201.md), SHA-256 `663350a2c9a19d4001d05a89edbe4ed16a27f455eb246478ca03d5580b42c12c`
- Restricted raw HPROFs, marker dictionaries, and corrected outputs: `D:\SEC065-heap-t168-api35-0fef38a`, outside Git; the original 16-Hprof manifest SHA-256 remains `315854b38be3e4cf8de198ef853e06350130597e9fbabfd9304deca45649be14`; the supplemental 52-entry analysis manifest SHA-256 is `b255a9452ee69797bff3af3ce8fe3afb3365065bee0f0e0030769c49045a29d5`.

## Reviewer action requested

Please record a separate supplemental disposition bound to this exact candidate and report digest. Reassess, at minimum, these rows where applicable:

- `U-APP-HEAP-AUDIT-VARIANT-001`
- `U-APP-MNEMONIC-LEAK-TEST-001`
- `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`
- `U-FIDO-MANAGEMENT-SEARCH-OWNER-001`

Review the active-owner and terminal observations against the restricted raw HPROFs. The originally reported terminal passkey marker through Cleaner / `CharsetEncoderICU.allocatedInput` traversed `java.lang.ref.Reference.referent` and was not a strong root path; this rooted-passkey interpretation is withdrawn. The corrected analysis found 0/5 target passkey slots rooted at terminal. The earlier API 29 mnemonic provider-retention path was likewise withdrawn after reference-aware reanalysis. Keep unknown-origin unrooted matches, the debug-enabled emulator scope, and unavailable production/native/provider observations explicit. Identify any additional rows supported by these exact captures, and leave unsupported rows unresolved. Do not claim production signing/R8, zeroization, release readiness, or T168 completion from these dumps.

The reviewer response should name the reviewer and role, affirm independence, include the review date, list affected row IDs and rationale, state each revised or carried-forward disposition, and preserve the original response and disposition unchanged.
