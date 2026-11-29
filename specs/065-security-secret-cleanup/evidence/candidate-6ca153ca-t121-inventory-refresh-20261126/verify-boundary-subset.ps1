[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$RepositoryRoot)
$ErrorActionPreference='Stop'
$e=Join-Path ([IO.Path]::GetFullPath($RepositoryRoot)) 'specs/065-security-secret-cleanup/evidence'
$full=@(Import-Csv (Join-Path $e 't121-independent-review-worklist-candidate-6ca153ca-20261126.csv'))
$subset=@(Import-Csv (Join-Path $e 't121-boundary-applicability-review-candidate-6ca153ca-20261126.csv'))
$expected=@($full|Where-Object{[string]::IsNullOrWhiteSpace($_.boundary_ids)})
if($full.Count -ne 641){throw "Expected 641 full worklist rows; found $($full.Count)."}
if($expected.Count -ne 501){throw "Expected 501 no-boundary rows; found $($expected.Count)."}
if($subset.Count -ne $expected.Count){throw "Subset row count mismatch: $($subset.Count) vs $($expected.Count)."}
$byId=@{};foreach($r in $full){if($byId.ContainsKey($r.usage_id)){throw "Duplicate full-list ID $($r.usage_id)."};$byId[$r.usage_id]=$r}
$seen=[Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach($r in $subset){if(-not $seen.Add($r.usage_id)){throw "Duplicate subset ID $($r.usage_id)."};if(-not $byId.ContainsKey($r.usage_id)){throw "Unknown subset ID $($r.usage_id)."};$source=$byId[$r.usage_id];foreach($field in @('source_path','candidate_source_sha256','classification_ids','boundary_ids','terminal_events','revision_scope','recorded_revision','recorded_status','evidence_ids','finding_ids')){if($r.$field -cne $source.$field){throw "Copied metadata mismatch $($r.usage_id): $field."}};if(-not [string]::IsNullOrWhiteSpace($r.boundary_ids)){throw "Nonblank boundary ID in subset $($r.usage_id)."};foreach($field in @('reviewer_disposition','reviewed_candidate_source_and_test_hashes','assertion_by_applicable_terminal_outcome','uncovered_outcomes_or_runtime_gaps','inapplicability_rationale','reviewer_name_and_date')){if(-not [string]::IsNullOrWhiteSpace($r.$field)){throw "Reviewer field populated $($r.usage_id): $field."}}}
"Candidate=6ca153ca3531c3336c007eec15ed63df2d21285f"
"Full rows=$($full.Count); expected blank-boundary rows=$($expected.Count); subset rows=$($subset.Count); unique subset IDs=$($seen.Count)"
"Copied metadata mismatches=0; nonblank boundaries=0; populated reviewer fields=0"
"Subset SHA-256=$((Get-FileHash (Join-Path $e 't121-boundary-applicability-review-candidate-6ca153ca-20261126.csv') -Algorithm SHA256).Hash)"
