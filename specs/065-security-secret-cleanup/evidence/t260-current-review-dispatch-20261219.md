# Feature 065 — T260 current independent-review dispatch

**Date:** 2026-12-19  
**Overall status:** T260 remains open. This dispatch requests two separate candidate-bound review decisions. Do not transfer conclusions between the candidates or from prior review rounds.

## Packet integrity

Before reviewing, verify the packet SHA-256 values against their .sha256 sidecars and verify each packet's included manifest. Preserve the sealed inputs and prior responses unchanged.

| Scope | Candidate / tree | Packet | ZIP SHA-256 |
|---|---|---|---|
| Provider-state release runtime | cdddfe926577fe0027f9d8242f6049f04d7947cb / 76686a20bda3eb7b5bf9c4fd191da9f29c9085bf | 	260-provider-state-runtime-cdddfe92-20261219-r2.zip | $providerHash |
| Original R8 dexdump-count method | 6bc58586fa92ef65ca798495268f2421deab24a5 / ee83212ac76b1727cfa003a169216c8b679cfe0 | 	260-dex-format-investigation-20261219.zip | $dexHash |

The DEX addendum references the sealed original R8 packet 	181-production-r8-evidence-6bc58586-r2-20261219.zip (SHA-256 a75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a). Send that original packet alongside the DEX addendum if the reviewer cannot access the local evidence directory.

## Decision A — Provider-state runtime

Review eviewer-instructions.md inside the provider packet. The exact candidate passed all four ProductionProviderRegistrationTest cases on Nokia 5.4/API 31 using R8-minified release variants. The observed pre-loader branch was synthetic-sentinel:bc-absent; this is **not** a platform-provider replacement run. The APKs used a newly generated local self-signed test identity, not Play/publisher signing. The packet discloses missing contemporaneous pre-build checkout/submodule receipts and installed-byte hashes, plus the unsuccessful follow-on default ADB restart. Decide whether this bounded result is acceptable with limitations or whether a fresh, fully receipted device run and/or publisher signing is required.

## Decision B — DEX count discrepancy

Review eviewer-instructions.md inside the DEX addendum. The verified original script searched dexdump output for Landroid/util/Log;->, suppressed stderr and did not check native exit codes. AOSP's dexdump fixture renders method calls with the ;. separator. This provides a concrete false-negative cause for the original all-DEX zero observation, but does not by itself prove the supplemental parser's 26 calls. Decide whether the original zero must be rejected as evidence, what independent cross-check is needed to accept a count, and whether the 17-provider/service subset can be separately dispositioned.

No DEX parser or disassembler was run for this addendum. Any DEX execution still requires an applicable explicit approval and demonstrated outbound-network denial. Telemetry sender and payload remain Unverified because event-specific process/network records remain inaccessible.

## Reviewer response

For each decision, record reviewer name/role, date, eligibility and conflicts, candidate/tree, disposition, evidence references, rationale, accepted limitations, remaining prerequisites and response-manifest hashes. A reviewer may accept one scope and leave the other unresolved. Keep the two decisions distinct.

## Separate open gates

This dispatch does not close T260, T181 or T207 and does not grant production, publisher-signing, release, hosted-integration, publication or promotion acceptance. DEX approval and network isolation, telemetry attribution, T181/T207 decisions and any fresh runtime capture remain separate requirements.

## Reviewer instructions

- Provider packet instructions: 	260-provider-state-runtime-cdddfe92-20261219-r2/reviewer-instructions.md.
- DEX packet instructions: 	260-dex-format-investigation-20261219/reviewer-instructions.md.
- Return separate candidate-bound decisions and do not alter the sealed source packets.
