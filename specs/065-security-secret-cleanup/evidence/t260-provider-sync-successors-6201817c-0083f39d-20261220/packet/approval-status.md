# Separate DEX approval status — 2026-12-20

The DEX gate is independent of the runtime signing decision and the provider-runtime packet review.

A concrete approval request was prepared previously at `specs/065-security-secret-cleanup/evidence/t260-dex-runtime-review-response-20261219/DEX-APPROVAL-REQUEST.md`. It binds the proposed Android SDK Build Tools 37.0.0 `dexdump.exe` SHA-256 `f870af85191214f8f59d78e6a27748f00e724bbcce362115347014419969bcce` and the three exact archived DEX hashes. It requests approval for the exact invocations, a deterministic fail-closed report reader, retained stdout/stderr/exit codes, and policy-enforced network denial plus an approved harmless connectivity-denial probe.

Status remains **prepared, not submitted or approved**. The current session tool inventory exposes no approval-submission interface. The normal command escalation path would authorize and start an action; it is not a suitable way to obtain advance approval for a DEX execution that must not yet run. No DEX executable, DEX parser, packet DEX verifier, or network probe was run in this follow-up. The previous automatic approval-review stop and unknown Visual Studio telemetry connection remain disclosed; this packet does not attribute that connection to `dexdump`.

Next action: the approval authority/platform environment owner must submit or adjudicate the exact request and provide an approved, policy-isolated runner with demonstrable egress denial. Until both are recorded, the historical all-DEX `0` and supplemental `26` remain disputed, and the 17-class result remains report-only. Telemetry sender and payload remain Unverified.
