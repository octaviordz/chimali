# T168 d441834 exact-source consent use-case host supplement

Date: 2026-12-08

## Candidate binding

- Candidate source commit/tree: `d44183459dc63d8c4cd18a3cccf344f592f0bcea` / `0b677241f27a84057192422cd27ea73495840807`
- Canonical candidate capture reference: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Usage row: `U-CONSENT-USECASE-001`
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt`, SHA-256 `1686f06acd037fbe3a3eeb29c8832b77aa800c485f6347b5eec73e4a80d1005f`
- Test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCaseTest.kt`, SHA-256 `60d47940c75b6587d22c60b381a6896a6a912dc22783d5dfa4c6d4fdf34392a4`

The candidate reviewer response currently marks this row `Unresolved` with `matching_suite_count=0`. This separate author-run supplement executes the exact candidate source and test source without modifying either or the sealed candidate packet.

## Run and result

Command:

```text
gradlew.bat :feature:fido2:testAndroidHostTest --tests "com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest*" --rerun-tasks --console=plain
```

Result: **33 tests passed, 0 failures, 0 errors, 0 skipped** across eight JUnit XML reports. The focused cases include:

- erasing an accepted consent owner when a downstream collector fails;
- erasing owners after statistics-flow failure or rejected admission;
- erasing recent-consent owners on a failed flow;
- erasing the consent owner when repository storage fails or is cancelled.

`gradle-output.txt` and the eight copied XML reports preserve the execution evidence. `verify-consent-usecase.py` binds the candidate tree, exact source/test blobs, reviewer row, report set, test totals and cleanup-case names.

## Limits

This is synthetic JVM host-test evidence for selected consent-use-case ownership and cleanup paths. It does not establish Android SQLite/native behavior, WAL or media erasure, heap reachability, provider/runtime copies, production R8/signing, or real-secret behavior. It is supplemental and outside canonical capture `d2175280`; independent reviewer reassessment is required before changing the row disposition. Keep T168 open.
