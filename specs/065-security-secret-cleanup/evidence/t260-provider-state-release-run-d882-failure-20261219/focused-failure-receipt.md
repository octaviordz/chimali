# T260 historical release-provider failure receipt

The packet-bound focused log for `d882912acb6f17c1087a077d70295b99257259bc` records `PRE_LOADER_BC_BRANCH=synthetic-sentinel:bc-absent` before the test runner reports `NoSuchFieldError: No field INSTANCE` in the provider-replacement test. The retained redacted JUnit XML reports four cases and one failure. The log establishes the marker-to-failure order. It does not establish production-path failure or a successful replacement.

The log matched its original manifest SHA-256 `2fccf5e5f0a4910fb332a102a6d29ee5ce29aae749aed25e9afa9bec235fe637`. This receipt omits the device installation path. The separate preflight transcript also matched its original manifest SHA-256 `8ac8bccd0c2eae009997aeba5f2f1a4b1e94f8f757e6d3e86677be13a49aa0c0`. It records no usable device at preflight and an emulator startup failure, which are separate from this later instrumentation result. No DEX inspection or workload was run for this receipt.

The original local JUnit XML and README match the packet manifest. Their
SHA-256 digests are:

- `junit-results.xml` `07c6b8bf558c242b856a7ae3f04948142f264b89f6047097d31ebf6d875f4734`
- `README.md` `f63fe31db2a41dc0e389d887f789f49a5e089cfedd6a514de520962d0cd73235`

An element-by-element comparison of the XML found one changed property
value. Test case names, counters and failure text are identical. Use
the local original for exact manifest checks and the tracked redacted
copy for reviewing the test outcome.
