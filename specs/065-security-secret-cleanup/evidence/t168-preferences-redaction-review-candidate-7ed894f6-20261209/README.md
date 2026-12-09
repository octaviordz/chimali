# T168 focused reviewer packet: wallet-seed diagnostic redaction

## Scope

Candidate `7ed894f6ab32de37f0d2b2afa4e61bdb878f7903` adds a custom `UserPreferences.toString()` that redacts `encryptedWalletSeed`, plus a synthetic-marker regression assertion. This packet asks for a candidate-specific assessment of that narrow diagnostic representation change and whether it changes any part of `U-PREF-MODEL-001`. It does not request acceptance of ciphertext persistence, wallet deletion, immutable snapshots, heap cleanup, iOS/file protection, backup, or platform runtime behavior.

## Candidate-bound evidence

- Candidate/tree and source blob hashes: `candidate-binding.json`.
- Capture: API 35 Android ATD run `672fc314-add5-4088-94ca-9d6455c164b4`, complete collection, test suite passed; exact manifest and selected artifacts are included.
- `UserPreferencesSerializerTest`: 9 tests, 0 failures/errors/skips, including `diagnosticsRedactEncryptedWalletSeed()`.
- Comparison: `TransformedTargetComparisonOnly`, passed against accepted baseline run `5826020c-430c-4dc2-82cd-3bee8014a5ae`; promotion is false, publication is Pending, integration is Unverified.
- Target baseline provenance and digest are in `target-baseline-binding.json`.

## Review requested

1. Confirm the exact source, test, capture, and comparison bindings with `python -B verify.py`.
2. Assess whether the redacted `toString()` closes the **diagnostic disclosure** subclaim for this model.
3. State whether the wider `U-PREF-MODEL-001` disposition remains Unresolved or changes only within a narrower scope. Give rationale and limitations.
4. Do not carry forward any disposition from candidate `9972d843`; this packet concerns a different exact candidate.

T168 remains open. This focused packet is not a release, integration, production-R8, or overall security approval.
