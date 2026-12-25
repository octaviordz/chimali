# Independent reviewer instructions — T237 candidate `5e507937`

Run `python verify.py --repository <Chimali checkout>` first and verify `FILE-SHA256SUMS.txt`. Do not modify this packet.

Return two separate decisions, each with candidate/tree, reviewer identity/role/date, eligibility and independence statement, disposition, rationale, evidence references and accepted limitations:

1. T181 `U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001` at `5e507937a283201fee633315f16d2c404b560532` / tree `0fc587b4a1ce6de7786d2c006e65fd9486d57307`.
2. T188 `USAGE-U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001` at `5e507937a283201fee633315f16d2c404b560532` / tree `0fc587b4a1ce6de7786d2c006e65fd9486d57307`.

Assess the staging-admission exception path, downstream collector failure and post-emission cancellation separately. Confirm same-reference preconditions, exception propagation and cleanup checks for the hydrated credential and source-row arrays. Decide whether the evidence supports bounded task-specific dispositions or requires a specific additional check. Do not carry forward a disposition from predecessor `b4833602`.

Evidence is synthetic host/JVM output from a worktree with unrelated changes. No T207 disposition is requested. Do not infer device/heap/provider/native/OS cleanup, physical erasure, production R8/signing, release, hosted integration, publication, promotion or task closure. Return the completed response and SHA-256 manifest for verification.
