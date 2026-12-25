# Independent reviewer instructions

1. Verify ZIP SHA-256, ZIP CRC and every entry in `SHA256SUMS.txt`; preserve the packet unchanged.
2. Disclose whether you authored/materially contributed to the implementation or tests, prior review participation, and actual conflicts.
3. Confirm candidate commit/tree and source bindings. Review the tracked source snapshots, both test sources, three other untracked build inputs, and disclosed worktree delta.
4. Review the JUnit XML, each test's filtered instrumentation logcat, captured Gradle output, device identity and APK digest record. Keep in mind that both launcher implementations exercised in these tests are fakes; the tests do not invoke Android's actual biometric dialog or a production registration ceremony.
5. Return separate T181 and T207 decisions for each of the two row IDs above, with rationale and accepted limitations. Keep the rows unresolved until response hashes and exact IDs are independently verified.
6. Return completed responses, a disposition report and a SHA-256 manifest. Do not infer T188 closure, production/release, hosted integration, publication or promotion acceptance.
