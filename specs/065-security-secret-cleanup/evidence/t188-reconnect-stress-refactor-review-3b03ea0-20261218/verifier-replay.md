# T188 reconnect stress packet replay

The verifier and source bindings are recoverable from the committed sibling ZIP. Both match the local packet byte for byte. Run the extracted verifier with `--repository <checkout>` pointing to a checkout at `3b03ea06`. The verifier also checks that checkout HEAD contains the same stress-test source, so running against a later branch can fail even when the archive is intact.

Replay against the historical checkout passed all packet hashes, candidate/tree/parent and five source bindings, and confirmed the retained R15 row was Unresolved. No device workload was executed.
