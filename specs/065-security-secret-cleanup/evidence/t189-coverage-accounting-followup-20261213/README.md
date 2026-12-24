# T189 coverage accounting follow-up

## Purpose

This supplemental packet records the reviewer-returned T189 response and a reproducible comparison of the candidate and accepted-target module reports against their repository aggregate reports. It does not replace or modify the sealed R5 packet or the returned reviewer files.

Use this packet together with `evidence/t189-independent-review-package-b19dc8b-20261214.zip` (SHA-256 `cd996eff8506dfc7358dabab4d9ac6c61349aa7efbd78f3f21d265cf60ff663c`). The coverage candidate is `f5c86b1db57df8926b6a335992ea84c9892f01bf`, tree `303f346161f123c3e049d6f963188371db17a76b`, run `089dd2ef-5681-423b-846d-09e39dfdde68`. The accepted transformed target is run `5826020c-430c-4dc2-82cd-3bee8014a5ae`.

## Reviewer response preservation and verification

The returned files are preserved under `reviewer-response/`. Their `SHA256SUMS.txt` verifies all three listed response artifacts with no mismatch. The CSV responses contain the expected two R4 source IDs and the single R5 coverage ID, all requested reviewer fields are populated, and the source response's packet-owned columns match the exact R4 input rows.

The stated reviewer identity is `Codex (OpenAI), security reviewer`. The reviewer says they did not author the original T188 response or T189 implementation “in this session,” but explicitly says prior agent identity is not independently attested. Therefore this response is retained as supplemental material and is not counted as an eligible independent review or used to close any independent-review gate.

## Accounting comparison

Counters below are instructions (`covered / missed / total`). For the difference column, module totals minus the repository aggregate are shown.

| Capture | Sum of module XML/counters | Repository XML/counters | Difference |
| --- | ---: | ---: | ---: |
| Candidate `f5c86b1d`, run `089dd2ef` | 107,232 / 49,764 / 156,996 | 108,112 / 48,818 / 156,930 | −880 / +946 / +66 |
| Accepted target `5826020c` | 74,081 / 59,062 / 133,143 | 75,381 / 57,680 / 133,061 | −1,300 / +1,382 / +82 |

The full difference in each run is localized to two classes in `:core:common`. All other class instruction totals match between each module XML and its corresponding repository XML.

| Capture | Class | `core_common.xml` total | `repository.xml` covered / missed / total |
| --- | --- | ---: | ---: |
| Candidate | `OutcomeKt` | 176 | 69 / 58 / 127 |
| Candidate | `FunctionalCatchingKt` | 147 | 5 / 125 / 130 |
| Accepted target | `OutcomeKt` | 176 | 72 / 39 / 111 |
| Accepted target | `FunctionalCatchingKt` | 141 | 5 / 119 / 124 |

The retained inventories list each class identity once across modules. I also compared XML class-name sets: the combined module-report set and repository-report set match exactly, with no duplicate module class names (1,617 classes for the candidate and 1,417 for the accepted target). The two instruction totals still differ for the named classes. Duplicate or missing class names therefore do not explain the discrepancy. The evidence shows a repeatable report-input difference for these two classes in both candidate and accepted target. It does **not** establish which compiler/report input caused the difference or whether the existing comparison policy intentionally permits it. Repository XML and `counters.json` agree with each other; that agreement alone does not reconcile the per-module denominators.

The published comparison still reports floors, compatibility and regression as passed, but the implementation plan requires compatible unique denominators. The coverage accounting question therefore remains unresolved pending an independent technical disposition or a corrected, reproducible capture. Do not infer a coverage failure from this arithmetic alone; do not endorse the accounting as reconciled either.

## Exact artifact hashes

Hashes below are the retained files' SHA-256 values. The original run manifests in each `manifest.json` bind the XML reports and counters to their capture.

| Artifact | SHA-256 |
| --- | --- |
| Candidate `counters.json` | `9ec93b1b5de30f26f04ff4ca7c2e0fc1ea4e485fea9f37d1ed8ef2da64842c70` |
| Candidate `reports/repository.xml` | `1bf7d42062cd66bb0994bad6cf252b9347dd9b6e8c2febd3d3fd594b2953e47a` |
| Candidate `reports/modules/core_common.xml` | `943230433ecad491a91fa6c7295e9362cec6318702cacb80fb764c5d3c8d4975` |
| Candidate `inventory.json` | `a078b8b9cfd6d936d6ee96a73e6355e04b11ca2508e0a14fa7e1e8251f2bf354` |
| Accepted target `counters.json` | `10a2d3fb2fe0b33f997a19d0b22af5af9986c6c81731b9169c3118cafcdc12b7` |
| Accepted target `reports/repository.xml` | `cdc4e4f9446f3a42362a7f20333ec856154225b4c240a850fd2a3e514451e638` |
| Accepted target `reports/modules/core_common.xml` | `cf6e83f8f73614c02469f988127ab70eba041edfe25ad4108cf1582742e76b0f` |
| Accepted target `inventory.json` | `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c` |

## Current status

T189 remains open. Source and consent-test decisions in the returned review are supplemental pending reviewer eligibility confirmation. The coverage decision is explicitly unresolved. Comparison-only status remains `promotion_eligible=false`, `integration=Unverified`, `publication=Pending`; no production, release, hosted integration, T168 or T181 acceptance is granted.
