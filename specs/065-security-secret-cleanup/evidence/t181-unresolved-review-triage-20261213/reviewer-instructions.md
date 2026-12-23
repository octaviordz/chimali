# T181 focused reassessment request — four removal rows (c90dcff6)

**To:** independent reviewer of record for the T180 consolidated review.
**Candidate:** `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` /
tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.
**Scope:** exactly four `review_item_id`s. Do not reassess other rows here.

## Rows

| review_item_id | removed source | reviewer-stated gap (T180) |
|---|---|---|
| `USAGE-U-CORE-PASSKEY-REPOSITORY-API-001` | `core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/PasskeyRepository.kt` | removal proven by absence + green build/tests; no dedicated "no references" grep artifact bound to c90 |
| `USAGE-U-CORE-PASSKEY-SERVICE-API-001` | `core/domain/src/commonMain/kotlin/com/chimali/core/domain/service/Fido2Service.kt` | same absence-proof limitation |
| `USAGE-U-CORE-PASSKEY-USECASE-API-001` | `core/domain/src/commonMain/kotlin/com/chimali/core/domain/usecase/passkey/PasskeyUseCases.kt` | same absence-proof limitation |
| `USAGE-U-FIDO-CREDENTIAL-SELECTION-DIALOG-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/CredentialSelectionDialog.kt` | same absence-proof limitation |

## New evidence supplied

`no-references-c90dcff6.md` (same directory) — `git grep -l` at the
candidate commit, filtered to source files (`.kt/.kts/.java/.xml/.pro`
under app/, core/, feature/, data/, domain/, ui/, macrobenchmark/,
benchmark/, shared/, tools/). Result: **zero qualified references** for
all seven removed symbols, including these four. Simple-name hits are
annotated per row (same-named classes in other packages, e.g.
`com.chimali.fido2.domain.service.Fido2Service`, and one substring match
`SyntheticPasskeyIdentityOwners`).

## Requested disposition

For each of the four rows, please provide a row-specific disposition
(Accepted with limitations / Unresolved / Rejected or other explicit
value) with rationale addressing:

1. Whether the qualified/unqualified reference search is adequate for the
   removal claim, including aliases, reflection, and generated paths.
2. Whether removal-by-absence plus the green c90 build/tests and this
   grep artifact closes the row's owner claim.
3. Any residual limitation you want carried (e.g., dormant UI state,
   provider/native copies).

## Integrity

- Verify `reassessment-SHA256SUMS.txt` before relying on any file.
- The original T180 response CSV is unchanged; this is a focused
  follow-up, not a rewrite.
- Candidate tree access is available in the worktree at
  `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6`
  (detached `c90dcff6`); the v3 review package
  `D:\temp\t180-review-package-c90dcff6-20261213-v3.zip` contains the
  candidate-source snapshot and prior response.
