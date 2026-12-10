# Canonical comparison replay — candidate `04d8da83`

Replayed from the copied review packet using only the included pinned coverage tools, candidate capture, and accepted target read-back.

## Commands

```powershell
$packet = '<packet-root>'
$tools = Join-Path $packet 'trusted-harness/tools/coverage'
$run = Join-Path $packet 'candidate-run'
$resolved = & (Join-Path $tools 'resolve-accepted-baseline.ps1') `
  -EvidenceRoot (Join-Path $packet 'accepted-target') `
  -CandidateBundle $run `
  -ExpectedTargetCommit 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
  -ComparisonOnlyTransformedTarget
$baseline = $resolved | ConvertFrom-Json
& (Join-Path $tools 'verify.ps1') `
  -RunBundle $run `
  -ComparisonBundle $baseline.comparison_bundle `
  -AcceptedBaselineIndexPath $baseline.accepted_baseline_index `
  -PolicyPath (Join-Path $tools 'policy.json') `
  -ChangedPathsFile $baseline.changed_paths `
  -OutputDirectory '<new-output-directory-outside-candidate-run>' `
  -ComparisonOnlyTransformedTarget
```

## Result

The packet baseline resolver returned `TransformedTargetComparison` with comparison-only mode enabled. The canonical verifier exited 0 and reproduced the stored decision:

- Collection: `Complete`
- Tests: `Passed`
- Floors: `Passed`
- Compatibility: `Compatible`
- Regression: `Passed`
- Comparison result: `Passed`
- Promotion eligible: `false`
- Publication: `Pending`
- Integration: `Unverified`
- Stored decision equivalence: `true` (decision type, comparison result, regression, and aggregate coverage match)

The first replay attempt exposed a packet-completeness issue: four required trusted-harness files had not been copied. The packet now includes the exact pinned versions of `tools/integration-ci.ps1`, `tools/local-ci.ps1`, `.github/workflows/coverage.yml`, and `.github/workflows/coverage-report.yml`; the subsequent replay passed. This did not change the candidate capture, target baseline, or stored comparison decision.
