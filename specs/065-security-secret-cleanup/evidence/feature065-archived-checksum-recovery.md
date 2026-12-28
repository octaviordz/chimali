# Recovering archived Feature 065 checksum payloads

Each retained sidecar identifies a ZIP already preserved inside the committed archive shown below. Follow the member paths from left to right and compare the recovered bytes to the sidecar digest.

| Checksum sidecar | Committed archive and member path |
| --- | --- |
| [t181-device-verifier-preservation-followup-20261216.zip.sha256](t181-device-verifier-preservation-followup-20261216.zip.sha256) | `t181-t188-independent-followup-review-packet-20261216.zip!t181-device-verifier-preservation-followup-20261216.zip` |
| [t181-production-r8-evidence-6bc58586-r2-20261219.zip.sha256](t181-production-r8-evidence-6bc58586-r2-20261219.zip.sha256) | `t260-runtime-review-packet-6bc58586-20261220.zip!prior-inputs/t181-production-r8-evidence-6bc58586-r2-20261219.zip` |
| [t181-t188-unresolved-followup-f5c86b1-20261215.zip.sha256](t181-t188-unresolved-followup-f5c86b1-20261215.zip.sha256) | `t181-t188-consolidated-review-20261215-v2.zip!packets/t181-t188-unresolved-followup-f5c86b1-20261215.zip` |
| [t188-paired-device-model-redaction-followup-20261217.zip.sha256](t188-paired-device-model-redaction-followup-20261217.zip.sha256) | `t181-t188-independent-review-batch-20261217.zip!packets/t188-paired-device-model-redaction-followup-20261217.zip` |
| [t260-provider-state-followup-20261219.zip.sha256](t260-provider-state-followup-20261219/t260-provider-state-followup-20261219.zip.sha256) | `t260-clean-compile-review-intake-20261219.zip!incoming-addendum/revision-3-review-packet.zip!sealed-review-packet-db78-20261219.zip!t260-provider-state-followup-20261219.zip` |
| [t260-r8-t181-t207-review-request-20261219.zip.sha256](t260-r8-t181-t207-review-followup-20261219/t260-r8-t181-t207-review-request-20261219.zip.sha256) | `t260-runtime-review-packet-6bc58586-20261220.zip!prior-inputs/t260-r8-t181-t207-review-request-20261219.zip` |
