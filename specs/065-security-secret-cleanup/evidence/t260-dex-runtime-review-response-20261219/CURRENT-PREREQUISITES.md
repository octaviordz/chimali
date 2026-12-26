# T260 remaining prerequisites — checked 2026-12-19

Candidate: `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.

## DEX approval and network denial

- Applicable approval for the specific DEX inspection is not present. The earlier DEX attempt was stopped by automatic approval review after an unexpected Visual Studio telemetry connection with unknown payload. This does not establish that `dexdump` caused that connection.
- A concrete request is in `DEX-APPROVAL-REQUEST.md`; it binds the proposed SDK Build Tools 37.0.0 executable hash and three archived DEX input hashes. The request is prepared for submission, not approved.
- No execution environment with policy-enforced egress denial or denial receipt is available. The current workstation has not been changed to alter firewall/network controls.
- **Action owner:** approval authority/platform environment owner must approve the exact method and supply or authorize a network-denied execution environment plus a controlled connectivity-denial check. The project owner cannot substitute for that approval.
- Until both approval and demonstrated denial are recorded, do not execute `dexdump`, the packet PowerShell verifier, or any DEX parser.

## Production-equivalent runtime

- The candidate's release build requires all four `CHIMALI_RELEASE_*` variables and a non-debug production keystore. At this check, each variable was absent (only presence was checked; no secret value was read or recorded). The build file explicitly does not fall back to the Android debug key.
- `adb -P 5038 devices -l` timed out after eight seconds; no current device identity was established.
- No clean checkout at the exact 6bc candidate, production-signed release APK, install receipt, or exact-candidate production runtime report is available in this packet.
- **Action owners:** the project/release owner must identify the authorized production signing identity and permitted secret-delivery process; the device owner must provide an authorized target. No key was generated, exported or substituted.
- **Owner criteria still needed for a reproducible pass:** confirm what counts as production-equivalent signing (expected certificate fingerprint/identity, without sharing private material), required release/R8 variant, permitted instrumentation/test APK signing, target device/API, required provider origin/state, and whether test sources must be in the reviewed candidate or may be a separately hash-bound test artifact. The current security claim requires exact-candidate reflective crypto/provider behavior; the candidate source test directly constructs a BC provider and does not itself prove production global provider registration/priority/restoration.

## Telemetry

No event-specific process/network record establishes sender or payload. Keep both Unverified unless authorized event-level evidence becomes available.
