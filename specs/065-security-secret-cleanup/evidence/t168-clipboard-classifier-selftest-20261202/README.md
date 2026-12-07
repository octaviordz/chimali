# Clipboard Controller Synthetic Validation — 2026-12-02

- Base candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Candidate source was not changed. The classifier is a working-tree harness change: `tools/security/clipboard-observation-classification.ps1` SHA-256 `375ba6478be0b22e207c16f59cc67dc0c08444cc779242bc8b2c4a22b5f06f0f`.
- Synthetic test harness: `tools/security/test-clipboard-controller-synthetic.ps1` SHA-256 `ca0485258198afb771985e8b0171d20fea50fdf5dc10c525c176158fd0f29751`.
- Controller under test: `tools/security/run-clipboard-observation.ps1` SHA-256 `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`.
- Result: all 20 synthetic controller cases passed; see `test-output.txt`.
- The first attempt used default `D:\temp` and failed while writing the `marker-cleanup-unavailable` case output. D: had about 4.7 MB free. Rerunning with `TEMP` and `TMP` redirected to `C:\temp` passed all 20 cases. This is a temporary-volume constraint, not a product test failure.
- The changed classifier accepts `SkippedOwnershipUnavailable` as “Passed with limitation” only when the independent observer reports `replaced`; if Chimali’s marker still matches, the case remains Failed.
- This is harness validation for an uncommitted change, not candidate-bound reviewer disposition or Android runtime evidence.
