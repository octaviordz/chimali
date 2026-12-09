# T168 focused review: vault detail disposal

## Review scope

This packet requests a candidate-specific review of three vault detail screen cleanup rows: password detail, credit-card detail, and secure-note detail. The screen composables already own a `DisposableEffect(payload)` that calls `payload.clearMemory()`. The new instrumented tests show each concrete detail screen is removed from the composition and every supplied mutable payload/custom-field `CharArray` is overwritten.

The tests ran on both Xiaomi Mi A2/API 29 and Android Test ATD/API 35: 3/3 passed on each device. The test source was present as exact Git blob content in candidate `5e7a8df0afdfac0cb66cfb459af4d94ee2005672`; the verifier independently checks the Git blob. These focused runs are supplemental device evidence and were run before the test commit was created; they are not claimed as artifacts of the later canonical coverage capture.

The canonical candidate capture is `ab8c47ee-efc8-4236-ac73-467b35e98db1` on API 35 ATD. Its comparison against accepted transformed target `5826020c-430c-4dc2-82cd-3bee8014a5ae` passed floors, compatibility, and regression in `TransformedTargetComparisonOnly`; promotion is false, publication Pending, and integration Unverified. The packet includes manifest, inventory, counters, changed paths, removal proof, decision, and baseline provenance.

## Limits

The tests prove mutation of the supplied arrays only after the composable leaves composition. They do not prove erasure of immutable `String`/`AnnotatedString`/Compose text-layout copies, rendering or accessibility caches, OS screenshots, heap/native buffers, clipboard state, production R8/signing, or release behavior. Do not disposition the password clipboard-copy row from this packet. No earlier candidate disposition transfers automatically. T168 remains open.

## Requested reviewer action

Run `python -B verify.py`, then disposition each row in `review-response-template.csv`, stating whether this evidence supports the narrow screen-owned mutable-buffer cleanup claim and what remains unresolved. Preserve the stated limitations.
