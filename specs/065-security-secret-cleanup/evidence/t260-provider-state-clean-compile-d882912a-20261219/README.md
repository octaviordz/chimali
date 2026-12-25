# T260 provider-state clean compile addendum

The revision-3 reviewer packet and response remain sealed. This additive package corrects the compile-provenance record and supplies a fresh compile from a clean checkout of candidate `d882912acb6f17c1087a077d70295b99257259bc` / tree `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`.

## Transfer package

- `t260-provider-state-clean-compile-addendum-d882912a-20261219.zip`
- ZIP SHA-256: `4b8b359aea5ab75937dc080e603cfd312c4deaeae358dfd8619b9c066157978f`
- ZIP sidecar: same name with `.sha256` suffix.
- Inner manifest SHA-256: `d3776ae8665e159d809a64297fbece1fd1d6c2d8080c3ef6612abd160358f88a` (8 payload entries).

Start with `reviewer-instructions.md` inside the ZIP. The package includes the original revision-3 packet and response unchanged, the candidate test-source snapshot, the clean compile transcript, its verifier and the compile-provenance correction.

## Validation and limits

`verify_clean_compile.py` passes exact commit/tree/parent/source checks and confirms Gradle 9.6.0 with JetBrains JBR 21.0.10 completed the focused offline instrumentation-source compile (156 tasks executed). No instrumentation test or DEX tool ran. The clean temporary clone and Gradle home were removed after validation. T. A.'s disposition remains **Unresolved pending production-equivalent instrumentation**; the four runtime cases still require an authorized signed target and reachable authorized Android device.

The complete evidence folder manifest is `SHA256SUMS.txt`; its digest is in `SHA256SUMS.txt.sha256`. Run `verify_evidence.py --repository <candidate-repository>` to check the folder manifest, transfer ZIP and compile binding.
