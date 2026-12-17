# Reviewer instructions

Independently reassess only `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001` at candidate `f3a3bb755edee07b7675a44e4735eb190dfafdfb` / tree `157ddd39b6891833ba067f95c60fe1051439de71`.

1. Verify `SHA256SUMS.txt`; run `python verify.py --repository <repository-containing-candidate-commit>` and confirm the named candidate/tree/parent/source identities. The verifier resolves the recorded commit directly and does not require it to be current `HEAD`.
2. Inspect the source snapshots and exact-candidate JUnit report/log. Confirm the new test ran and passed.
3. Decide whether the evidence supports replacement, disposal and accessibility-output claims, and whether it changes the prior Unresolved disposition. Provide a row-specific disposition, rationale and limitations.
4. Distinguish clearing mutable credential owners from immutable strings or copies retained by Compose, Android, accessibility services, heaps, native/provider or OS layers.

Do not carry the decision to another candidate or infer production, physical-device, heap-erasure, release, hosted-integration or overall T188 acceptance.
