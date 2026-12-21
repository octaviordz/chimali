# A0 log-directory packet inventory erratum

The combined reviewer response identifies a mismatch between the sealed log-directory child packet's reviewer instructions and its actual report inventory. The reviewer instructions say “five exact-candidate host reports.” The packet contains two JUnit XML reports, plus source snapshots, provenance, and the command log. The source snapshots are not test reports.

The two reports bind to candidate `c3116e95f388b7ce0d68b2e5bf601cec8b851841` / tree `9b1c1572dc87918a393752a127b42145f4f147df`:

| Report | Tests | Failures | Errors | Skipped |
|---|---:|---:|---:|---:|
| `TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml` | 12 | 0 | 0 | 0 |
| `TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml` | 4 | 0 | 0 | 0 |
| **Total** | **16** | **0** | **0** | **0** |

The child packet's README also states the verified total of 16/16. This erratum corrects the report-count wording only. It does not modify or reseal the child packet, change either T181/T188 disposition, or broaden the test scope. The execution uses a synthetic JVM temporary directory; Android `filesDir`, iOS runtime destination, backup and permission policy, and physical erasure remain unverified.

