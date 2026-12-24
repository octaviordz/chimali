# Run record

- Candidate commit/tree: `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / `74bd66f8195204095968b0484127be29b6643e24`.
- Command: see `run-command.txt`; Gradle 9.6.0 direct distribution, JBR 21.0.10+1-1163.105-jcef, Windows x64, offline, no daemon/configuration cache, forced rerun.
- Outcome: Gradle exit 0; 45 tests captured across the five mapped reports plus one explicitly excluded schema report. Included mapping: 44 passed, zero failures/errors/skips. Excluded schema report: 1 passed, zero failures/errors/skips.
- Worktree: dirty. Packaged relevant source/build inputs were independently compared with candidate Git blob IDs and match. This is not clean-checkout execution evidence.
- Warnings: `shrunkDebug` is debuggable with minification enabled (AGP disables optimization/obfuscation in that variant); Gradle deprecation and Kotlin/Android API opt-in/deprecation warnings are retained in `gradle-console.log`.
- No device, heap, production R8/signing, or runtime destination capture was performed.
