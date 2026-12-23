# Eligible independent-review follow-up — T181 / T188 / T241

Date prepared: 2026-12-17  
Purpose: obtain fresh, eligible decisions for four exact-candidate scopes. T. A.'s response is supplemental context only and must not be counted as formal independent-review credit.

## Review input and integrity

Supplemental response: `evidence/t181-t188-t241-supplemental-review-response-ta-20261217/TA-four-20261217.zip`  
ZIP SHA-256: `8b087c3a70c1f4fd316b25b2d2bb358fa27c751f414acedfab292d86fb6c454e`  
Response-manifest SHA-256: `6af8cfd6f20398cd0ea61f4f34b15ff4e3badbed22e654944ba65df216c8374`

The supplementary response and all four sealed candidate packets were integrity-checked. The preserved `VERIFICATION.md` records exact checks and boundaries. T. A. disclosed prior participation in the f5 T188 assessment and related reviews, including T241/A6; the reviewer expressly classified all four results as supplemental. Do not convert those decisions to formal eligible credit based only on the owner's cross-session confirmation.

## Packets and decisions requested

### 1. T241 delayed prompt callback ownership

- Packet: `evidence/t188-t241-independent-review-batch-20261217.zip`, child `t241-registration-prompt-callback-independent-review-c3116e95-20261217.zip`.
- Child ZIP SHA-256: `bd07585e9670ad3954ff2c27283204dc8f6f098bf5af66992c189c2742b90672`.
- Candidate: commit `c3116e95f388b7ce0d68b2e5bf601cec8b851841`, tree `9b1c1572dc87918a393752a127b42145f4f147df`.
- Assess whether the fake-launcher delayed-success test, exact 1/1 API 35 run, attempt accounting and production seam justify task completion with limitations. T. A. concluded Complete with limitations for fake launcher/session behavior only. Real BiometricPrompt ceremony remains unverified.

### 2. T188 registration-prompt screen row

- Packet: same batch ZIP, child `t188-registration-prompt-screen-review-c3116e95-20261217.zip`.
- Child ZIP SHA-256: `5f388390c4380aad995aaaf0635e2af9e3d3f73ef2aa5568f98c16ff0de16aa6`.
- Row: `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`.
- Candidate: `c3116e95f388b7ce0d68b2e5bf601cec8b851841` / tree `9b1c1572dc87918a393752a127b42145f4f147df`.
- Assess callback routing, replacement-session isolation and disposal cancellation. T. A. accepted this bounded claim with limitations; direct biometric error/cancellation callback handling remains unresolved. Preserve the existing A6 biometric-identity disposition; do not duplicate it.

### 3. T188 paired-host schema

- Packet: same batch ZIP, child `t188-paired-host-schema-followup-20261217.zip`.
- Child ZIP SHA-256: `b8f193af8482281ab12147a5a06a968e34bc1da66907675ad6942c86b28399ef`.
- Row: `USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001`.
- Candidate: commit `440009e7017e68c83875e20f07355ad34b4d4b1b`, tree `a24825adf4232d35f269575484993177be9f0d91`.
- Assess targeted logical deletion, survivor preservation, repository Flow agreement and retained host JDBC report. T. A. accepted the logical-deletion claim with limitations; Android migration behavior, WAL and durable-media erasure remain unverified.

### 4. T181 device-test harness precondition

- Packet directory: `evidence/t181-device-test-harness-assumption-217156c-20261216/` (14-entry manifest; includes the candidate-bound APK and execution records; do not create a duplicate large archive).
- Candidate: commit `217156ca121b3e4453176502ba7ab36fdfa233d7`, tree `f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2`.
- Row: `U-FIDO-PERF-OVERHEAD-CONTROL-DEVICE-TEST-001`.
- Assess whether replacing `check` with JUnit `assumeTrue` correctly turns disabled tracing into an unmet prerequisite and whether the retained API 35 transcript is adequate for that narrow claim. The zero-test Gradle attempt is excluded. No successful workload pass is claimed. API 29 execution and clean-checkout APK execution remain unverified.
- The separate source-hash erratum is at `evidence/t181-device-test-harness-assumption-217156c-erratum-20261216/`. Original packet metadata remains unchanged; the corrected source file SHA-256 is `d96fa3d2ada100c060c364fbba86eb3de6a210bec269dbb070927b67c596fdca` and the Git blob is `5c60dc35a62edc4db22c30ad94e1051ddce0f40a`.

## Verification commands

Extract `evidence/t188-t241-independent-review-batch-20261217.zip` to a temporary directory and run `python verify_batch.py` from that extracted directory. Then run the candidate verifiers from the repository root:

```powershell
python evidence/t241-registration-prompt-callback-independent-review-c3116e95-20261217/verify_packet.py --repository . --archive evidence/t241-registration-prompt-callback-independent-review-c3116e95-20261217.zip
python evidence/t188-registration-prompt-screen-review-c3116e95-20261217/verify_packet.py --repository . --archive evidence/t188-registration-prompt-screen-review-c3116e95-20261217.zip
python evidence/t188-paired-host-schema-followup-20261217/verify.py --repository .
python evidence/t181-device-test-harness-assumption-217156c-20261216/verify_packet.py --repository .
python evidence/t181-device-test-harness-assumption-217156c-erratum-20261216/verify_erratum.py --repository . --original-packet evidence/t181-device-test-harness-assumption-217156c-20261216
```

The T181 erratum also has two focused tests in `test_verify_erratum.py`.

## Reviewer eligibility and return format

The reviewer must not have authored or participated in the relevant remediation, test, earlier assessment, or prior review of these same scopes. State reviewer name/role, independence basis including cross-session authorship, date, exact candidate binding, disposition, rationale, evidence checked and limitations for each of the four scopes. Return four distinct completed response records and one SHA-256 manifest covering every returned artifact. If participation creates uncertainty, disclose it and do not claim formal independent-review credit.

## Preservation and decision boundaries

- Preserve T. A.'s supplemental response, the original packets, the T181 erratum, A6, R.B.'s independent T242 response, and all historical f5/c90 records unchanged.
- Do not apply T. A.'s supplemental decisions to formal T181/T188 tallies or overlays. T181 R10 remains 65 Accepted with limitations / 18 Unresolved; T188 R12 remains 70 / 26 at `c3116e95`.
- Keep T241 open until an eligible response is verified. Keep T181 and T188 open under their full criteria.
- These reviews do not decide T189 target publication, candidate comparison, T207 closure, release, production, hosted integration or promotion.
