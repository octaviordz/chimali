# Reviewer instructions: T162 target refresh `584b3eff`

This handoff is for the exact target run `584b3eff-c473-4b5b-b138-03c31fe8ccfe`. Review the copied evidence in `D:\temp\sec065-t162-review-delivery-bc3f4ab-portable.zip` and record your findings in `t162-agp951-target-refresh-review-bc3f4ab-20261130.md`. The review is independent of the implementation author and does not approve the candidate or release.

## Verify the handoff

1. Extract the ZIP to a new directory. Confirm every file listed in `SHA256SUMS.txt` matches its SHA-256 digest. Treat any missing, extra (except `SHA256SUMS.txt` itself), or mismatched file as a review finding.
2. Confirm the run bundle's `manifest.json`, `inventory.json`, `counters.json`, verifier `decision.json`, and whole-bundle digest match the formal packet.
3. Confirm the copied `trusted-harness` files match the exact hashes in `run-bundle/manifest.json` and that the packet binds harness commit `bc3f4abb8bb61dad2aada4494e4918c8da26dd8a`, tree `279269cf8519f155d2351dca85df8fc5fcbf5a3a`, and clean status.
4. Inspect `trusted-harness/tools/coverage/test-policy.ps1` and its fixtures for the transformed comparison-only and promotion-rejection cases. Review `validation/policy-suite.log` (580/580) and `validation/local-ci.log`; both are checksum-listed. The latter is a local check and does not establish hosted integration.
5. Independently confirm `origin/main` is still commit `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
6. Verify the tested target `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / tree `8830363360905650fdf8206b1e5f30a6b8a4d62c` differs only by the documented AGP `9.4.1` → `9.5.1` catalog change. Use the included transform record, exact original/tested version catalogs, and patch; verify `toolchain-resolution.txt` confirms AGP `9.5.1`.
7. Assess 219 suites / 1,347 passed tests, zero failures/errors/skips, all applicable floors, the repository totals (`75,384 / 133,061` instructions and `4,692 / 8,024` branches), and the retained `:core:bluetooth` target counts (`304 / 365` instructions, `12 / 21` branches).
8. Review the limitations and publication conditions in the formal packet. The result is eligible for a transformed-target baseline refresh only; overall integration remains Unverified and candidate/release acceptance is out of scope.

## Record the disposition

Edit only the **Reviewer record** section of the formal packet. Include reviewer name/role, independence from the implementation author, disposition, review date, findings/rationale, accepted limitations, and confirmation that you reviewed the exact run, bundle/manifest digests, original/tested target identities, and harness commit/tree. Do not edit measurement results or verifier evidence.

Return the completed packet and its new SHA-256 digest. The target is not eligible for publication until this exact-run independent review is recorded and authenticated owner/admin acceptance, guarded publication, and archive read-back succeed. Candidate recapture and canonical comparison remain pending those gates.
