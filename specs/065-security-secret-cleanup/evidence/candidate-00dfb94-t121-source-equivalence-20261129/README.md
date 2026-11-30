# Candidate 00dfb94 T121 Source Inventory Crosswalk

- Candidate commit: `00dfb94b8cbf41214b93302b99f5924e2cc34a38`.
- Candidate tree: `1ff8840a2709104eae2eb42a68e91d25304881c3`.
- Baseline source inventory: `candidate-e703-t121-inventory-refresh-20261128/source-inventory.json`.
- Crosswalk: `source-inventory-crosswalk.csv`; it contains all 732 inventory paths and compares the inventory's source hash with the candidate Git-tree content hash.
- Result: 731/732 hashes match. The only mismatch is `gradle/libs.versions.toml`, which changes the Android Gradle Plugin version from 9.4.1 to 9.5.1. This build-tool change requires explicit reviewer assessment; the crosswalk is not a T121 disposition or a claim that all 732 files are unchanged.
- Method: hashes were calculated from Git-tree archived file bytes at the exact candidate commit, not from the possibly EOL-normalized working tree. No source content was changed by preparing this crosswalk.
- Limits: source equivalence does not transfer T121 row-level dispositions automatically and does not establish T123 coverage comparability. T123's measurement fingerprint includes AGP, so its e703 baseline does not match this candidate's AGP 9.5.1.

The CSV and this README are pinned in `SHA256SUMS.txt`; the manifest does not hash itself.
