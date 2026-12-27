# T181 database-schema source recovery

The packet verifier passed the exact tree checks, five byte-identical source bindings, tracked Gradle configuration comparison, historical JUnit report, response template, original manifest and ZIP CRC. Recover the five source snapshots with `git show <commit>:<repository_path>` using [candidate-equivalence.json](candidate-equivalence.json). Either candidate yields the same snapshot bytes. Compare the recovered SHA-256 with the original packet manifest.

The preserved report records three passing cases at `4d986988`. The report belongs to that historical run. The source equivalence to `5e1a51` does not establish execution at the later candidate.
