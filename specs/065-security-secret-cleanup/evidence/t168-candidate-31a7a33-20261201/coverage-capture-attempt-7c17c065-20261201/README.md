# T168 exact-candidate coverage capture attempt

Date: 2026-12-01

Run `7c17c065-b142-47be-95d0-3a07110fe08a` used the clean candidate checkout at commit `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03`, trusted harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, published comparison target `f1fd56baf8641cea99edc7fafa8725fdda21044c` / transformed target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`, and API 35 ATD emulator `emulator-5554`.

## Result

Capture is **Incomplete** and test status **Failed**. The app instrumentation suite reported 4 failures and 4 gated heap-audit skips out of 22 tests. `StartupTest` and three production vault/passkey wiring tests failed with `IllegalStateException: There are multiple DataStores active for the same file: .../com.chimali.shrunk/files/datastore/user_preferences.pb`. The exact candidate's synthetic heap-audit graph loads the production `dataStoreModule` against the same app files directory; closing its Koin graph does not stop the DataStore instance, and later production-graph tests encounter the duplicate active store. Other app instrumentation and the FIDO device tests passed.

The capture has no canonical counters or production inventory, no complete candidate bundle, and no candidate comparison can be run from it. It must not be used for comparison or promotion. The full retained attempt artifacts are in `capture-run/`; SHA-256 values are listed in this directory's `SHA256SUMS.txt`.

## Remediation evidence

The current uncommitted test worktree uses a per-run synthetic preferences file under the instrumentation cache for the heap-audit Koin fixture and isolated storage for the production vault/passkey test graph. Its device suite passed 22 tests on each of Mi A2/API 29 and API 35 ATD: 18 passed, 4 gated heap-audit cases skipped, no failures/errors. That worktree evidence is documented in `../worktree-app-test-state-cleanup-20261201/README.md`. The changes are not in candidate `31a7a33`; a new committed candidate and a fresh clean capture are required.

## Limits

This failed attempt is retained only to explain the capture blocker. It is not candidate-bound coverage evidence, independent security review, heap evidence, release R8/signing evidence, or a canonical comparison. T168 remains open.