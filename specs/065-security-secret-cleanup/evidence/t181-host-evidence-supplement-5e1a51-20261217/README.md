# T181 exact-candidate host-evidence supplement

Candidate: `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`.

This supplement carries current-candidate host evidence for four unresolved T181 rows: CTAP response temporary owners, synthetic test credential-ID buffers, the diagnostic log-directory contract/writer, and the ML-DSA cross-engine host fixture. Five included JUnit reports total 44 passed, 0 failed/errors/skips. The run also executed one schema audit-time test (1/1), preserved under `reports-excluded/`; it is excluded from these row claims because it does not test the schema row's persistence/deletion or secret-row cleanup claim. Thus the run accounts for 45 tests while the reviewed row crosswalk accounts for 44.

All packaged relevant owner/test/implementation/fixture and build inputs match the exact candidate Git blobs. The broader worktree was dirty; it was not a clean-checkout run. The complete console log includes Gradle/AGP/Kotlin warnings. No device workload was run.

This evidence is limited to the mapped host tests. It does not establish physical/device or provider/OS behavior, immutable-string erasure, database/native/WAL/media erasure, Android production log-directory behavior, or release/R8/signing. It makes no disposition change by itself.
