# Independent review — T260 provider synchronization candidates

Reviewer: T. A., independent security reviewer. Review date: 2026-12-19 (local). Candidate 6bc58586fa92ef65ca798495268f2421deab24a5 / tree eee83212ac76b1727cfa003a169216c8b679cfe0. Candidate 0083f39dbed8e97ce46216a518c3b9829a1fa10d / tree 8c2c7f96c1785a25970fbe778199ecb56476cfd0. The packet is dated 2026-12-20; the review date is the local date.

## Independence

The owner has confirmed cross-session independence. I did not author or materially contribute to the relevant implementations or tests to the extent known from this session and the supplied record; I cannot independently audit all other sessions. I previously reviewed T260 DEX, telemetry, provider-state and focused R8 evidence. Prior participation is disclosed and, under the owner rule, is not by itself disqualifying. No actual conflict is identified in the supplied record.

## Integrity and verification

Outer ZIP SHA-256 c7858bc027d76669570364a821dbe07ffd46553c51f415efbf33d74736ce89c8 matched, CRC passed, and the included verifier passed 45 payload file hashes, successor candidate/tree and source-blob Git bindings, the preserved 6bc archive hash/CRC and retained runtime receipt checks. The prior 6bc ZIP SHA-256 bc75d2e6897e71e1aa8af5363c45b90141ab540fc1a360195bd06292110abae9 matched; its 49-entry manifest and CRC passed. Its three nested prior input archives also passed CRC. APK and retained installed-readback SHA-256 values were independently recomputed and match pairwise. Signatures and package targeting are based on retained apksigner/aapt output; I did not independently rerun those tools, a device workload or a build. No DEX tool, DEX-invoking verifier or substitute parser was executed. Originals remain unchanged.

## Decisions and follow-up

The six separate candidate-bound decisions and their rationale are in review-response.csv. The 0083 runtime is accepted only for the observed single-device synthetic-sentinel scope. The five other requested decisions remain unresolved. For 6bc the identity assertion failure is actual; the proposed startup race is plausible, not proven. The successor does not cure the historical 6bc run. For 0083, explicitly update and verify the canonical mapping and independently reconcile exact-candidate DEX evidence under the applicable approved process before completing the full row decisions. A real platform-provider execution is needed for a claim about that branch.

Under the owner's documented decision, local test signing is appropriate for the stated release-configured test. No nonexistent production signing key is imposed as a prerequisite. DEX approval is prepared but not submitted or approved, and network denial remains unproven. Sender and telemetry payload remain Unverified. These decisions do not grant T260, T181 or T207 task closure, production or release acceptance, hosted integration, publication or promotion.
