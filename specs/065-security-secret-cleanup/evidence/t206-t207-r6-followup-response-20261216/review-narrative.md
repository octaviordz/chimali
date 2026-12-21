# Independent Security Review — T181/T188 Follow-up Reassessment

**Reviewer:** T. A.  
**Role:** Independent security reviewer  
**Review date:** 2026-12-16  
**Overall disposition:** Four accepted with limitations, including one documented evidence-preservation exception.

## 1. Executive disposition

| Review item | Task | Disposition |
|---|---|---|
| R5-F01 verifier preservation | T181 | Accepted with limitations — documented exception |
| Captured diagnostics helper | T181 | Accepted with limitations |
| CTAP response builder | T181 | Accepted with limitations |
| CTAP response builder | T188 | Accepted with limitations — supersedes previous Unresolved |

**R5-01 no longer needs to remain Unresolved for the bounded evidence-integrity assessment.** The historical verifier-preservation discrepancy must remain permanently documented.

The earlier T188 captured diagnostics helper disposition remains unchanged.

No additional mandatory implementation remediation was identified within these four review scopes.

## 2. Reviewer identity and independence

I authored previous independent reassessments, including the R5 review and its subsequent follow-up. I did not author the implementations under this review or the original T188 response.

I rely on the project owner's previously recorded confirmation of session and cross-session independence from the implementation authors and original T188 response author.

I cannot independently audit authorship across other sessions. If the existing independence confirmation excludes these candidates, classify this response as supplemental pending confirmation of eligibility.

## 3. Evidence verification

### Transfer archive

```text
t181-t188-independent-followup-review-packet-20261216.zip
```

**Expected and independently verified SHA-256**

```text
ceb69df95a5752c51f247623a41eb19cdcd092aa97f603574e330edae2754988
```

### Verification results

| Verification | Result |
|---|---|
| Transfer archive SHA-256 | PASS |
| Outer bundle manifest — 5 entries | PASS |
| Captured diagnostics manifest — 15 entries | PASS |
| Verifier-preservation manifest — 8 entries | PASS |
| CTAP response-builder manifest — 9 entries | PASS |
| Original device evidence manifest — 14 entries | PASS |
| Original evidence manifest pinned digest | PASS |
| Preserved current verifier digest | PASS |
| Original verifier discrepancy reproduced | PASS |
| Fail-closed preservation regression tests | PASS — 4/4 |
| Captured diagnostics candidate/source verifier | PASS |
| Captured diagnostics retained host tests | 1/1 passed |
| CTAP candidate/source verifier | PASS |
| CTAP retained host tests | 12/12 passed |

I independently verified the archive and manifest digests before substantive review. I executed the supplied Python verification logic and preservation regression tests.

I inspected the candidate-bound Kotlin implementation and test sources, retained JUnit XML reports, relevant Gradle output and previous diagnostic-helper review record.

The retained Kotlin test reports were assessed without independently rebuilding or rerunning the underlying Gradle tests.

The sealed input archives were preserved.

---

# 4. T181 — R5-F01 verifier-preservation exception

**Review item:** `R5-F01`

**Candidate commit**

```text
217156ca121b3e4453176502ba7ab36fdfa233d7
```

**Candidate tree**

```text
f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2
```

**Disposition: Accepted with limitations — documented preservation exception.**

## 4.1 Independently established facts

The originally reviewed verifier was pinned to the following SHA-256.

```text
18b641fd1c7f669c9ce124a42c1a34ee6caeaa80ec907f1b0a4dd76d05e1f576
```

The currently preserved verifier has the following SHA-256.

```text
d45e5c2fad5a59c4c8e5983e93895b2f833e75bcccb3d0272ca1687db7026388
```

The original evidence manifest retains its previously verified SHA-256.

```text
bd06735046d720796e33393dfd047af65aabc7304f387f40002517a40c67cb90
```

All 14 manifest-covered evidence files independently matched their expected digests.

The separately preserved current verifier and the preserved manifest match their counterparts in the current evidence directory.

The verifier discrepancy remains genuine and reproducible.

## 4.2 Original verifier availability

I checked the retained reviewer working directories from my preceding R5 reviews.

**I do not possess an authentic retained copy of the original verifier matching the earlier pinned digest.**

The previous review established the original digest and inspected relevant source portions, but the complete original verifier bytes were not retained in my available reviewer artifacts.

I cannot provide authenticated original bytes or an original sealed archive.

Do not reconstruct a verifier from excerpts and represent it as recovered original evidence.

The original verifier's precise modification history, date and author remain unverified.

## 4.3 Assessment of the corrective controls

The follow-up packet establishes that:

1. Both historical verifier digests remain separately identified.
2. The independently pinned original manifest digest remains unchanged.
3. The currently observed verifier is preserved separately.
4. The observed discrepancy is explicitly disclosed.
5. The preservation logic checks verifier and manifest integrity before permitting invocation.
6. The mismatched verifier is rejected before execution.
7. Positive and negative regression tests exercise the preservation gate.
8. The unsuccessful search for the authentic original verifier is documented with a bounded search scope.

I executed the preservation verification and confirmed that it reproduced the mismatch without invoking the mismatched original verifier.

The four regression tests passed.

| Regression test | Result |
|---|---|
| Matching verifier and manifest pins permit invocation | PASS |
| Modified manifest rejected before invocation | PASS |
| Modified verifier rejected before invocation | PASS |
| Observed current verifier differs from original reviewer pin | PASS |

The success of the preservation test means that the discrepancy was reliably detected.

It does not establish recovery of the original verifier.

## 4.4 Basis for accepting the exception

The preceding R5 review independently established the original verifier digest before the discrepancy arose.

The original runtime evidence remains independently verifiable through its previously established manifest digest and all 14 matching payload entries.

The corrected source SHA-256 was separately verified during the previous reassessment.

The new supplement preserves the discrepancy and introduces an effective fail-closed verification control.

These collectively provide sufficient evidence to accept the documented exception for the bounded R5-01 metadata and evidence-integrity assessment.

Continuing to require recovery of potentially unavailable historical bytes would not materially improve the already established narrow runtime classification, provided the historical preservation limitation remains explicit.

## 4.5 Required historical record

Record the following information in the reassessment ledger or equivalent evidence-tracking document.

```text
review_item_id=R5-F01
disposition=Accepted with limitations
exception_type=Documented verifier-preservation exception
original_verifier_preserved=false
original_verifier_recovered=false
original_verifier_modification_history=Unverified
original_manifest_preserved=true
original_manifest_entries_verified=14
current_verifier_separately_preserved=true
original_verifier_digest_mismatch_confirmed=true
mismatched_verifier_invoked_during_reassessment=false
fail_closed_regression_tests_passed=4
prior_runtime_classification_changed=false
reviewer=T. A.
review_date=2026-12-16
```

The existing `preservation_evidence.txt` contains `original_packet_modified=false`. Clarify in an additive disposition note that this statement refers to the follow-up activity leaving the evidence directory untouched.

It must not be interpreted as an assertion that the directory is historically identical to its originally reviewed state.

Preserve the sealed supplement unchanged.

## 4.6 Remaining limitations

This acceptance does not establish:

- Recovery of the original verifier.
- Historical immutability of the original packet.
- When, why or by whom the verifier changed.
- Authenticity of any reconstructed original source.
- Successful execution of a trace-enabled workload.
- Clean-checkout APK attribution.
- API 29 rerun coverage.

Preserve the previous runtime accounting:

- One API 35 trace-disabled assumption skip.
- Zero successful trace-enabled workload executions from that run.
- Exclusion of the zero-test Gradle attempt.

## 4.7 Implementation instruction

Update R5-F01 and its parent R5-01 tracking entry to reflect **Accepted with limitations — documented preservation exception**.

Preserve the historical Unresolved decisions and link this independent reassessment as their successor.

Do not change either verifier digest.

Do not silently replace the earlier verifier pin with the current verifier digest.

If authentic historical bytes are subsequently recovered, verify them against the original pinned digest and append the recovery evidence.

No further device execution or mandatory verifier-recovery task is required for this bounded acceptance.

---

# 5. T181 — Captured diagnostics helper

**Review item:** `U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001`

**Candidate commit**

```text
eaef3145d3669d46f1f9dfdfabd866c7f7e96f25
```

**Candidate tree**

```text
3a9c1b2789fab5910175abe74391f801182b7ace
```

**Disposition: Accepted with limitations.**

## 5.1 Evidence reviewed

- `CapturedDiagnostics.kt`
- `CapturedDiagnosticsOwnershipTest.kt`
- `source-bindings.csv`
- Candidate commit and tree information.
- Focused Gradle execution output.
- Retained JUnit XML report.
- Prior T188 response in `prior-t188/36a1b0d9-response.csv`.

The verifier confirmed the exact candidate/tree, two source bindings, prior T188 row, toolchain information and focused host report.

**Focused execution:** 1 passed, zero failures, zero errors, zero skips.

## 5.2 Production and helper behavior

The reviewed test helper captures the previous global writer configuration and minimum severity.

It temporarily installs a diagnostic writer that retains message strings and rendered throwable stack-trace text.

Its `close()` implementation performs the following operations:

```kotlin
Logger.setLogWriters(originalWriters)
Logger.setMinSeverity(originalSeverity)
records.clear()
```

The ownership test supplies distinct synthetic markers for the direct diagnostic message and the throwable text.

Before cleanup, it establishes that the records were actually captured and that both markers are present.

After closing the helper, it checks:

- The captured record count is zero.
- The original message marker is absent.
- The throwable marker is absent.
- The previous writer configuration is restored.
- The previous minimum severity is restored.

The test therefore contains meaningful preconditions and postconditions for the reviewed ownership behavior.

## 5.3 Security assessment

The direct assertions adequately establish removal of captured message and rendered throwable-text references from the helper's collection in the tested lifecycle.

The test also establishes restoration of the observed global logging configuration.

The reviewed helper stores rendered throwable text. The evidence does not establish physical erasure of the original throwable, its underlying exception graph or immutable JVM strings.

This distinction must remain explicit in the ledger.

## 5.4 Effect on the previous T188 review

**The previous T188 disposition remains Accepted with limitations.**

The prior review record was present and independently checked.

The new candidate-bound evidence reinforces the existing conclusion without expanding its scope.

Do not create a duplicate T188 acceptance or count this as a newly resolved T188 row.

## 5.5 Accepted limitations

The evidence does not establish:

- Immutable-string zeroization.
- Immediate JVM garbage collection.
- Erasure of throwable objects or all exception references.
- Removal of copies retained by other logging sinks.
- Concurrent or overlapping global logger reconfiguration safety.
- Cleanup following an exception during logger restoration.
- Android runtime behavior.
- Production diagnostic confidentiality.
- Release, R8 or signing behavior.

The evidence is limited to the synthetic host/JVM test and bound helper implementation.

## 5.6 Implementation instruction

Record the T181 row as **Accepted with limitations**.

Preserve the previous T188 disposition and reference this candidate-bound supplement as additional evidence.

No further implementation change or focused execution is required for the reviewed reference-removal and logger-restoration contract.

---

# 6. T181 — CTAP response-builder ownership

**Review item:** `U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001`

**Candidate commit**

```text
eaef3145d3669d46f1f9dfdfabd866c7f7e96f25
```

**Candidate tree**

```text
3a9c1b2789fab5910175abe74391f801182b7ace
```

**Disposition: Accepted with limitations.**

## 6.1 Evidence reviewed

- `Ctap2ResponseBuilder.kt`
- `Ctap2ProtocolTest.kt`
- `candidate-identity.txt`
- `focused-gradle-run.txt`
- Retained JUnit XML report.
- Candidate source bindings and artifact digests.
- Packet verifier and manifest.

The verifier successfully confirmed the candidate/tree, both source bindings, four artifact digests, twelve focused test cases and three cleanup assertions.

**Focused execution:** 12 passed, zero failures, zero errors, zero skips.

The three specific ownership tests are assessed individually below.

## 6.2 Serialized authenticator-data cleanup

**Test**

```text
serialized authenticator data is exact and cleared after encoding operation
```

The test retains the actual serialized authenticator-data array supplied to the operation.

It verifies the serialized contents before cleanup and checks the retained array after the operation completes.

The post-operation assertion confirms that the original retained serialized buffer contains only zero bytes.

The test additionally checks preservation of the caller-owned RP ID hash and credential ID.

This is sufficient direct evidence for cleanup of the reviewed serialized temporary on the successful operation path.

### Limitation

The test does not separately inject an exception into this serialized authenticator-data operation.

The production `finally` implementation supports exceptional cleanup by inspection, but this specific exceptional path is not independently exercised by the retained test.

## 6.3 CTAP success-status payload cleanup

**Test**

```text
success status payload is erased after HID encoding and leaves encoded body borrowed
```

The test constructs a synthetic encoded body and invokes the success-status helper.

Within the callback, it:

- Captures the actual temporary payload reference.
- Verifies the CTAP success status byte.
- Verifies the expected encoded body contents.
- Creates an independent result copy.

After callback completion, the test verifies:

- The returned result copy retains the expected payload.
- The retained original temporary array is zeroed.
- The borrowed encoded body remains unchanged.

This establishes the ownership distinction between helper-owned temporary payloads and borrowed input data.

The assertion is performed before test teardown clears the retained references.

## 6.4 Injected HID encoding failure

**Test**

```text
success status payload is erased when HID encoding rejects it
```

The test retains the temporary payload reference before deliberately throwing an `IllegalStateException` from the encoding callback.

It verifies the nonzero expected payload contents before the injected failure.

Following propagation of the exception, the test obtains the same retained reference and verifies that every byte has been cleared.

The borrowed encoded body remains unchanged.

The relevant structure is:

```kotlin
withCtapSuccessStatus(encodedBody) { payload ->
    retained = payload
    assertContentEquals(
        byteArrayOf(CTAP2_OK, 0x21, 0x22, 0x23),
        payload,
    )
    error("synthetic HID encoding rejection")
}
```

The subsequent zeroization assertion operates on the previously retained reference.

This directly establishes cleanup of the helper-owned temporary payload on the tested exceptional exit.

## 6.5 T181 assessment

The implementation and direct assertions adequately establish the following local ownership contract.

| Ownership path | Assessment |
|---|---|
| Serialized authenticator-data temporary, successful operation | Accepted |
| Temporary success-status payload, successful operation | Accepted |
| Temporary success-status payload, injected failure | Accepted |
| Borrowed encoded body preservation | Accepted |
| Caller-owned authenticator input preservation | Accepted |
| Separate serialized authenticator-data exceptional-path execution | Unverified |
| Physical device HID transmission | Unverified |

The unverified items are outside the minimum evidence required for the bounded row disposition.

## 6.6 Accepted limitations

The evidence does not establish:

- Cleanup of every caller-owned response.
- Cleanup of independent copies created by encoders or downstream transports.
- Every possible CTAP failure or cancellation path.
- Actual BLE or HID device behavior.
- Platform-provider, native or operating-system buffer cleanup.
- Android or iOS runtime behavior.
- Physical memory or storage erasure.
- Production release, minification or signing behavior.

## 6.7 Implementation instruction

Record the T181 row as **Accepted with limitations**.

Preserve the successful and injected-failure assertions as separate supporting evidence.

No further mandatory implementation change or rerun is required for the reviewed local temporary-buffer ownership contract.

---

# 7. T188 — CTAP response-builder ownership reassessment

**Review item:** `USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001`

**Candidate commit**

```text
eaef3145d3669d46f1f9dfdfabd866c7f7e96f25
```

**Candidate tree**

```text
3a9c1b2789fab5910175abe74391f801182b7ace
```

**Previous disposition:** Unresolved.

**New disposition: Accepted with limitations.**

## 7.1 Independent rationale

The previous T188 row required additional evidence supporting direct cleanup of temporary CTAP response-builder buffers.

The new packet supplies direct observation of retained helper-owned arrays, including a temporary payload retained before an injected encoding failure.

The most significant evidence is the exceptional-path test establishing all of the following:

1. The temporary array initially contains the expected status-prefixed synthetic data.
2. The encoding callback obtains and retains the actual array.
3. The callback throws the expected exception.
4. Control exits through the helper's cleanup path.
5. The previously retained array contains zero bytes afterward.
6. The borrowed encoded body remains unchanged.
7. The test's own teardown occurs after the zeroization assertion.

This addresses the previously outstanding direct-observation gap for the temporary success-status payload.

The separate serialized-data success test further supports the response-builder ownership assessment.

## 7.2 Historical disposition handling

The historical T188 Unresolved decision must remain available as an immutable review-history entry.

Append this reassessment as its successor.

```text
review_row_id=USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001
previous_disposition=Unresolved
new_disposition=Accepted with limitations
supersession_reason=Direct retained-array cleanup evidence on successful and injected-failure paths
candidate_commit=eaef3145d3669d46f1f9dfdfabd866c7f7e96f25
candidate_tree=3a9c1b2789fab5910175abe74391f801182b7ace
reviewer=T. A.
review_date=2026-12-16
```

The new decision supersedes the earlier Unresolved disposition for this specific row and candidate-bound evidence scope.

Do not retroactively represent the earlier candidate as having contained these assertions.

## 7.3 Accepted limitations

The same host/JVM, synthetic-data, caller ownership, device, provider, native, operating-system, physical-erasure and production limitations identified in Section 6 apply independently to this T188 decision.

The injected failure is a synthetic callback rejection.

It does not establish the behavior of every real transport failure or platform-specific HID implementation.

## 7.4 Implementation instruction

Update the effective T188 row disposition to **Accepted with limitations**.

Retain the historical Unresolved entry and link it to this reassessment.

No additional mandatory T188 assertion or execution is required for the specifically reviewed historical gap.

---

# 8. Follow-up recommendations

## Advisory F01 — Evidence artifact preservation

For future sealed evidence packages, consider including verifier integrity within a separately pinned enclosing manifest or transfer archive.

Preserve a complete immutable archive of each externally reviewed packet alongside its digest.

This would reduce the likelihood of another verifier-preservation exception.

## Advisory F02 — Serialized authenticator-data exceptional exit

Consider adding a regression test that injects an exception into the serialized authenticator-data operation and directly checks the retained serialized array afterward.

The expected pattern is:

- Observe nonzero serialized content.
- Retain the same reference.
- Inject a synthetic exception.
- Confirm propagation.
- Check zeroization before teardown.
- Confirm preservation of caller-owned inputs.

This would provide symmetry with the existing temporary success-status payload failure test.

**Both recommendations are non-blocking.**

Use existing backlog items where appropriate. Do not create additional mandatory feature-completion gates from these recommendations.

---

# 9. Required tracking updates

Apply the following disposition changes to the applicable review ledgers.

| Scope | Previous state | Effective state |
|---|---|---|
| T181 R5-F01 | Unresolved | Accepted with limitations — exception documented |
| T181 captured diagnostics helper | Pending reassessment | Accepted with limitations |
| T188 captured diagnostics helper | Accepted with limitations | Unchanged |
| T181 CTAP response builder | Unresolved | Accepted with limitations |
| T188 CTAP response builder | Unresolved | Accepted with limitations |

Implementation requirements:

1. Preserve all previous reviewer responses and historical dispositions.
2. Append the new dispositions using the exact candidate bindings.
3. Record the R5-F01 preservation exception permanently.
4. Preserve both original and current verifier SHA-256 values.
5. Preserve the existing trace-disabled assumption classification.
6. Avoid double counting the previously accepted T188 diagnostic-helper row.
7. Keep the T181 and T188 CTAP decisions distinct.
8. Preserve previously recorded T217–T219 decisions.
9. Recalculate outstanding review counts from the authoritative ledgers.
10. Maintain all remaining unresolved findings and external gates.

These instructions do not authorize unrelated task closure.

---
