# Reproduce the historical SQLite checks

Copy `verify-sqlite.py` into a temporary directory. Create an `inputs` directory beside it.
Use a binary-safe Git export to retrieve the source files below from candidate
`f5c86b1db57df8926b6a335992ea84c9892f01bf`. The original paths and SHA-256
digests are in [provenance.csv](provenance.csv).

- `inputs/3.sqm`
- `inputs/PairedDevice.sq`
- `inputs/Fido2DatabaseCredentialMigrationTest.kt`

Compare the exported files to their recorded hashes, then run
`python -B verify-sqlite.py` in the temporary directory.

The verifier ran successfully using only the committed script and these three
Git exports. It confirmed consent context and retained credential and RP data
after reopening, and verified that target paired-address deletion survived
another reopen while the control entry remained. These are host SQLite checks
with synthetic data.
