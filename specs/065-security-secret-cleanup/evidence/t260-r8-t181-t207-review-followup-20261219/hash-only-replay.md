# Focused R8 hash-only replay

Run `python verify_request.py --repository <checkout>` from this directory with the original R8 inputs present. The [archive recovery index](../feature065-archived-checksum-recovery.md) identifies the retained R8 input ZIP. The verifier also requires the extracted input packet and the original tracking files at their recorded paths.

The replay passed archive SHA-256, sidecar, CRC and manifest checks. It verified the candidate commit, tree, parent and source blobs, confirmed that the original T181 and T207 ledger decisions remain Unresolved, and checked that the response template keeps those two scopes distinct. This replay verified retained data only. It did not run a DEX tool or produce new runtime evidence.
