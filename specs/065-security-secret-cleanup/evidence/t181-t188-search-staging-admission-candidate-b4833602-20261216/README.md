# T237 candidate review packet — search-flow owner cleanup

Candidate `b4833602b5d07acc32c54354382514eb3eba4432` / tree `50ee9bd5d4eac65c1068a5bf4d824eb3044bb3ed` (parent `62d647952426cc55d1d36e779df730d18f60b301`), with implementation base `266def6be7a1f282a2e6343c93b9c1fbfc8b1982`. This packet requests separate T181 and T188 dispositions for the shared search-flow ownership concern. It supersedes the predecessor T237 packet for the current request but preserves that earlier packet unchanged.

The implementation moves the credential admission guard into the domain model and applies it while `CredentialManagementViewModel` stages search results. The test suite directly covers two cleanup boundaries: (1) collector admission throws, requiring text owners and the credential-ID array to be erased while the identical exception propagates; (2) the repository emits a search result and the downstream collector throws, requiring hydrated text owners, credential-ID bytes and source row buffers to be erased.

Post-commit forced host run passed 93 tests, with no failures/errors/skips. The repository pre-commit hook passed. The worktree was not clean during execution; this limitation is explicit. Source Git blob IDs, candidate patch, reports, verifier, and instructions are included.
