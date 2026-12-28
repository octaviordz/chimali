# Source snapshot recovery

The [index](feature065-source-snapshot-blob-index.csv) records 65 locally available Git blobs whose raw bytes matched the manifest-bound snapshots. Recover each with `git cat-file blob <git_blob>` and verify its SHA-256. The index verifies byte recovery. Use the original packet bindings for candidate and execution provenance.

## Git history required for recovery

The 65 entries reference 57 distinct blobs. All 57 are reachable from local refs. The evidence branch history contains 55 of them. The two reconnect device-test snapshots for candidate `0b13944` require that candidate's history, which is separately retained. Keep that candidate ref with the evidence branch when transferring the repository.

The local ref `refs/heads/codex/t188-reconnect-callback-assertions` contains the exact candidate `0b139441ec979d312f070d50bc5c48bc1b2038aa`. Both device-test files resolve at that commit and match their indexed SHA-256 digests.
