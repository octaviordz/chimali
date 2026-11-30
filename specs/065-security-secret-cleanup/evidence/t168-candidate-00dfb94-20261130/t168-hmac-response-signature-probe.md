# T168 focused hmac-secret response signature probe

Candidate under review: `00dfb94b8cbf41214b93302b99f5924e2cc34a38` (tree `1ff8840a2709104eae2eb42a68e91d25304881c3`). The probe ran in a detached temporary worktree at that commit. The only worktree edit was the test-only patch retained beside this note; no product source was changed.

Command: `gradlew.bat :feature:fido2:testAndroidHostTest --tests '*Ctap2GetAssertionHandlerTest*' --no-daemon --no-configuration-cache --console=plain`.

Result: `BUILD SUCCESSFUL`; the candidate handler test suite reported 21 tests, 0 failures, 0 errors, and 0 skipped. The added probe generated a P-256 key pair, signed the original synthetic 37-byte authenticator data concatenated with a zero client-data hash, exercised the candidate `Ctap2GetAssertionHandler` with mocked assertion/CBOR collaborators, and captured the returned authenticator data and signature. The signature verified against the original data and did not verify against the modified returned data; the returned data had the ED flag set and extension bytes appended.

This is direct evidence of the candidate handler's response transformation when an extension output is supplied. The assertion and CBOR/use-case collaborators are mocked. It does not demonstrate remote-client interoperability, real authenticator storage or cryptographic provider behavior, or deployment reachability. The passing probe is an observation test that asserts the defect condition; it is not a product-correctness test.