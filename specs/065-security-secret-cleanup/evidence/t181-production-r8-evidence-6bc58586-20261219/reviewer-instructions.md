# Independent reviewer instructions

Review package: `t181-production-r8-evidence-6bc58586-20261219.zip`

1. Verify `SHA256SUMS.txt` and the transfer archive hash. Confirm the copied input files match their stated SHA-256 values and that the report binds the build to commit `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.
2. Inspect `r8-build-evidence.md`, `inputs/`, and the selected R8/DEX excerpts. Note that the build was from a dirty worktree, and only the listed Gradle/ProGuard inputs are asserted unchanged from HEAD.
3. Record two distinct decisions:
   - **T181** `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`: does the release R8 build and retained selected bytecode support a bounded acceptance, or is signed production-equivalent runtime evidence still required?
   - **T207**: is this evidence correctly mapped to that T181 row and limited to what was observed?
4. For each decision include disposition, rationale, exact candidate/tree, evidence references, and limitations. Keep the row unresolved if evidence is insufficient; do not infer runtime provider success from class presence.
5. State reviewer name/role, review date, and eligibility/independence from implementation and test authors. Disclose prior participation or conflicts. Return a completed response and SHA-256 manifest; preserve this packet unchanged.

This packet does not cover T188 and grants no release, production, hosted integration, publication, promotion, or overall task acceptance.
