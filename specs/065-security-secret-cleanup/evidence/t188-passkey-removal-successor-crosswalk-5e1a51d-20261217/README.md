# T188 removed Passkey API successor crosswalk

## Purpose and status

This packet reopens six historical T188 inventory-removal findings for a candidate-specific review of their successor contracts. The findings remain unresolved until an independent reviewer returns six separate dispositions. This is a source-and-retained-test crosswalk; it is not a fresh test run, a release decision, or proof that the removed API is behaviorally identical to its successor.

## Candidate binding

- Current review candidate: `5e1a51dcc3f596cfb893f6177d5b914079ed129f`
- Tree: `74bd66f8195204095968b0484127be29b6643e24`
- The historical source removal was commit `9972d843a02d1f924519e8c8f5875feb67ea22d6`.
- The original T188 inventory review was candidate `f5c86b1db57df8926b6a335992ea84c9892f01bf` / tree `303f346161f123c3e049d6f963188371db17a76b`. Its dispositions are preserved unchanged.

The current checkout has unrelated local modifications and untracked evidence. No clean-checkout test run is claimed. The current candidate sources and test files are Git-tracked and should be independently checked against the candidate tree.

## Crosswalk

The machine-readable six-row mapping is `successor-crosswalk.csv`. It maps each deleted contract to current successor source/tests and retained JUnit evidence. The retained reports were produced on their individually named earlier candidates, not on `5e1a51dc`; use them only where the source and test Git blobs match the current candidate. The CSV names each report's candidate and scope. No claim of a single exact-5e1a51dc build is made.

Key distinctions:

- The old generic `PasskeyRepository.updatePasskey` operation has no one-to-one successor. Current APIs expose narrower updates such as sign-count and last-used operations; do not claim generic update parity.
- The former `Fido2Service.makeCredential(CreatePasskeyRequest): Result<Passkey>` was replaced by a feature-level CTAP2/options flow returning `Outcome<MakeCredentialResult, DomainError>`. This is a changed API and lifecycle, not an equivalent method signature.
- The current repository uses explicit mutable-owner transfer rules for flows. Successful transfer makes the collector responsible for terminal erasure; producer cleanup for rejected emissions is separately tested in retained newer reports.
- The replacement identifier supports explicit protocol access to its encoded value. Redaction tests cover generic diagnostics, descriptor formatting, and validation errors, not every serializer or logging sink.

## Evidence and execution limitation

Retained evidence references are listed in `successor-crosswalk.csv`. Candidate-bound reports include the c90 FIDO host report set, the 5e507937 search-flow packet, the 440009e legacy service API follow-up, the a39d8801 credential-ID privacy packet, and the 47f91ecc repository cleanup report packet. These reports have different candidate bindings. The corresponding current source/test blobs must be checked before any report is treated as applicable.

A fresh focused host rerun was attempted but did not start. The Gradle wrapper could not acquire its cached distribution lock; direct Gradle startup then encountered a locked native-platform cache. Disabling native integration allowed the client to start, but the Java 25 runtime could not reserve VM memory. Java 21 was available, but its Gradle daemon hit the same locked native-platform cache. These are environment startup failures, not test failures. No test execution is claimed for this packet.

## Requested reviewer action

Review each `review_item_id` separately. For each row, assess whether the mapped successor source and retained candidate-bound assertions adequately address the original inventory concern, whether limitations are accurately stated, and whether an additional exact-candidate test is required. Return six row-specific dispositions, rationale, reviewer identity/role/date, candidate binding, and a SHA-256 manifest. Do not change the sealed f5 response or infer T181, T207, T188, production, release, integration, or promotion closure.

## Files

- `successor-crosswalk.csv` — six IDs, deleted contracts, successor mappings, evidence candidate IDs, and limitations.
- `review-response-template.csv` — one row per requested decision; packet-owned cells must be preserved.
- `reviewer-instructions.md` — transferable review checklist.
- `SHA256SUMS.txt` — hashes for packet contents, excluding itself.

