# Source snapshot recovery

The [index](feature065-source-snapshot-blob-index.csv) records 65 locally available Git blobs whose raw bytes matched the manifest-bound snapshots. Recover each with `git cat-file blob <git_blob>` and verify its SHA-256. The index verifies byte recovery. Use the original packet bindings for candidate and execution provenance.
