# Passkey event owner outcome supplement — candidate 3b

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Checkout: detached candidate worktree `feature065-candidate-3b349c`; source tree clean before the run; Gradle 9.6.0; Windows; launcher JDK 25.0.5.1 and Gradle daemon JDK 21.
- Invocation: `:feature:fido2:testAndroidHostTest --tests '*PasskeyEventStorageOwnershipTest' --tests '*PasskeyAggregateServiceImplTest' --console=plain --no-daemon --rerun-tasks`.
- Result: **45 tests across two reports passed; zero failures, errors, or skips.**

## Candidate source identity

| Source path | Candidate 3b SHA-256 |
|---|---|
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt` | `F391AD84ACBB7CA4022CA1BCF0FD537688F89E9F5A32B399DCA9A64022F26E48` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImplTest.kt` | `6827EEF875437646957D039C48D49CABDBFED9E75014B60BF5AF29BFCC10E5C3` |
| `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImpl.kt` | `9AD56D3DB5CCEC1CE73D9214B71910841AD459D1CA4E4A3C80F29B9FE5A93FDF` |

## Owner and outcome assertions

| Candidate usage | Independent test assertions observed in the exact-candidate suite | Remaining limit |
|---|---|---|
| `U-FIDO-EVENT-JSON-OVERFLOW-TEST-001` | `sensitive JSON capacity overflow erases the sanitized serialization copy`; companion cases cover serialization success/failure, growth replacement cleanup, exact mutable path selection and cancelled decode transfer. | Confirms the tested application-owned temporary copies; does not establish provider/runtime copies or every encoder consumer. |
| `U-FIDO-PASSKEY-EVENT-DECODE-TEST-001` | `mutable JSON decode erases extracted fields when reconstruction fails`; `passkey decoder erases decoded credential ID when sensitive field attachment fails`; `mutable JSON decode erases extracted fields when ownership transfer is cancelled`; success and immutable JSON wire compatibility cases also pass. | Decoder/provider and downstream caller lifetimes beyond the tested transfer are open. |
| `U-FIDO-PASSKEY-SNAPSHOT-DECODE-TEST-001` | `snapshot decoder erases decoded credential ID when sensitive field attachment fails`; `snapshot save and restore erase owned key and plaintext buffers`; `snapshot read erases query payload when key acquisition fails`. | Database driver/provider/native retention and caller lifetime remain open. |
| `U-FIDO-PASSKEY-STORAGE-ERROR-TEST-001` | `storage result sanitizes malformed UTF-8 failures and preserves cancellation` checks fixed failure text, absent cause/marker, and cancellation propagation. | The declared fatal-`Error` propagation outcome is not independently asserted in this class and remains open. |
| `U-FIDO-PASSKEY-EVENT-BATCH-TRANSFER-TEST-001` | Event and snapshot replay batch-transfer failures erase staged sensitive events; a first-row failure erases every already-materialized payload. | External borrower joins, SQL/native provider internals and heap release are outside this host run. |
| `U-FIDO-PASSKEY-AGGREGATE-ID-TRANSFER-001` | `registration erases command and event owners while returning independent state`; `invalid current Registered event returns a fixed failure and erases event metadata`; `cancelled registration append erases command and prepared event owners`; replay, snapshot hydration/fallback, and committed deletion-history cases also pass. | Provider/driver copies, post-return caller erasure, heap roots and all downstream terminal outcomes remain open. |

## Retained result reports

| Result XML | Tests | SHA-256 |
|---|---:|---|
| `candidate-3b-passkey-owner-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml` | 23 | `B5587EA7C718A57EC3A143F200CDA03EBF4AF618289BDE3FCAB05239714E46A2` |
| `candidate-3b-passkey-owner-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml` | 18 | `DE80ACC6BCD1CAFE0069FEC91FB2D0FDB998D19997CF310AB2631280AAA3FF7B` |

This is a bounded host-only reassessment of six owner usages. It does not close the complete 640-row classification/boundary audit, all per-owner terminal outcomes, or provider/platform retention. T121 remains open.
