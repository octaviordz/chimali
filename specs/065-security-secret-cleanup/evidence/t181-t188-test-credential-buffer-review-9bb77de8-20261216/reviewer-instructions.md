# Reviewer instructions

1. Verify all packet hashes and run `python verify_packet.py`.
2. Confirm the tested candidate identity, source hashes and one-pass JUnit result.
3. Review `TestCredentialIds.kt` and `TestCredentialIdsOwnershipTest.kt`; decide whether the callback assertion after `finally` directly proves temporary array clearing.
4. Keep the string input and returned Base64URL credential ID outside the cleanup claim.
5. Complete the response CSV with reviewer identity, independence from the original T188 response author and implementation author, disposition, rationale, evidence and limitations. Do not infer broader T181/T188, product, release, production or integration acceptance.
