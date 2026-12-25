# T237 candidate review packet — search-flow owner cleanup

Candidate `5e507937a283201fee633315f16d2c404b560532` / tree `0fc587b4a1ce6de7786d2c006e65fd9486d57307` (parent `b4833602b5d07acc32c54354382514eb3eba4432`), implementation base `266def6be7a1f282a2e6343c93b9c1fbfc8b1982`. This refresh adds a post-emission cancellation assertion to the prior search staging-admission and downstream-failure checks. The predecessor packet remains preserved; no reviewer disposition carries forward.

The implementation moves credential admission cleanup into the FIDO domain model and uses it while the management ViewModel stages search results. The focused tests cover rejected staging admission, downstream collector failure, and cancellation after a search result has been emitted. The cancellation case verifies cancellation propagation and cleanup of hydrated credential text fields, credential-ID bytes and source-row arrays.

The retained JUnit reports total 94 tests (16 + 46 + 32), with zero failures, errors or skips. Report timestamps are after the candidate commit and the source snapshots are byte-identical to candidate Git blobs. The execution worktree contained unrelated changes; clean-checkout execution is not claimed. An additional rerun attempted later failed before tests started because Gradle could not load `native-platform.dll` from the D: cache; the wrapper attempt could not access the existing C: distribution lock. Neither attempt is counted as a test result.

This packet requests separate T181 and T188 decisions. It does not request T207 disposition or claim device, heap, provider/native/OS, release R8/signing, production, integration, publication or promotion acceptance.
