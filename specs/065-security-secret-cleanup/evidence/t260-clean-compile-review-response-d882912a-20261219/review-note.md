# T260 clean-compile provenance addendum

T. A. | AI security reviewer | 2026-12-19

I did not author the candidate test, build or addendum. I reviewed the d882912a revision-3 packet and related T260 evidence. The owner confirms cross-session independence. No other known actual conflict; eligibility subject to verification.

Candidate d882912acb6f17c1087a077d70295b99257259bc / tree f11f6c41f553c0c8b466cca0477d0a065eac9ad8.

Disposition Accepted with limitations for the compile-evidence correction. Retain prior T260 provider-state disposition Unresolved pending the four-case runtime evidence.

The packet SHA-256 4b8b359aea5ab75937dc080e603cfd312c4deaeae358dfd8619b9c066157978f matches request and sidecar. ZIP CRC, eight payload hashes and two embedded prior ZIPs and manifests passed. Manifest SHA-256 d3776ae8665e159d809a64297fbece1fd1d6c2d8080c3ef6612abd160358f88a. verify_clean_compile.py passed against repository Git objects and the retained log. Candidate test Git blob is 854501bc6cd513473623a7c116e4781c689eeedd and source SHA-256 eeea25eec7bf808a9244205f5fab5761e10b59aef0c4cf9780fe3ca53613a7ab.

The retained transcript shows the focused compile task executed, BUILD SUCCESSFUL, 156 tasks executed and exit zero. It states JBR 21.0.10, offline and rerun-tasks. The correction document says the temporary checkout had clean Git status before and after. The included successful transcript and verifier do not themselves record independent Git status or HEAD/tree receipts from that checkout. The removed checkout cannot be inspected. Thus accept the compile evidence with that explicit operator-attested clean-checkout provenance limitation, not as independently proven checkout cleanliness. For future reproducibility retain before/after status, HEAD/tree/source-blob outputs with the build transcript.

The earlier dirty-build correction is plausible and documented. The stated working-tree blob 6e7fea821740b9603b189d95a1ab44eb06cba108 was not in the local object database and no changed source snapshot is packaged. Its comment-only character and temporal relationship were not independently confirmed here. The candidate blob be6c947bfd4456892e6868fe4c52f8af66a1c0dd is available. Do not describe the original run as clean.

The log warns shrunkDebug is debuggable and Android build tooling disables code optimizations and obfuscation for debuggable builds. This is test-source compilation, not a minified release execution. No runtime, branch marker, APK/signing or device result is included. Four focused cases and production-equivalent runtime remain outstanding. DEX discrepancy, telemetry attribution, T181/T207 and other closure decisions remain separate. No DEX tools or build were run by this reviewer.

T. A. | Typed reviewer attribution | 2026-12-19
