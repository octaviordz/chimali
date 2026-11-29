[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$RepositoryRoot)
$ErrorActionPreference='Stop'
$feature=Join-Path ([IO.Path]::GetFullPath($RepositoryRoot)) 'specs/065-security-secret-cleanup'
$inventory=Get-Content (Join-Path $feature 'source-inventory.json') -Raw|ConvertFrom-Json
$csvPath=Join-Path $feature 'evidence/t121-independent-review-worklist-candidate-6ca153ca-20261126.csv'
$rows=@(Import-Csv $csvPath)
if($inventory.commit -cne '6ca153ca3531c3336c007eec15ed63df2d21285f' -or $inventory.tree -cne '93d837dcb5244afc3714b30745d7e13efdd2ab2e'){throw 'Inventory candidate identity mismatch.'}
$usageMap=@{};foreach($u in $inventory.usages){if($usageMap.ContainsKey($u.usage_id)){throw "Duplicate inventory usage ID $($u.usage_id)."};$usageMap[$u.usage_id]=$u}
$fileMap=@{};foreach($f in $inventory.files){$fileMap[$f.path]=$f}
$duplicate=@($rows|Group-Object usage_id|Where-Object Count -ne 1)
$missing=@($inventory.usages|Where-Object{$_.usage_id -notin @($rows.usage_id)})
$extra=@($rows|Where-Object{$_.usage_id -notin $usageMap.Keys})
$sourceErrors=[Collections.Generic.List[string]]::new();$metadataErrors=[Collections.Generic.List[string]]::new()
foreach($r in $rows){
 if(-not $usageMap.ContainsKey($r.usage_id)){continue};$u=$usageMap[$r.usage_id]
 if($r.source_path -cne $u.inventory_file -or -not $fileMap.ContainsKey($r.source_path) -or $r.candidate_source_sha256 -cne $fileMap[$r.source_path].sha256){$sourceErrors.Add($r.usage_id);continue}
 $expected=[ordered]@{symbol=$u.symbol;application_owner=$u.application_owner;borrowers=(@($u.borrowers)-join ' ; ');classification_ids=(@($u.classification_ids)-join ' ; ');boundary_ids=(@($u.boundary_ids)-join ' ; ');requirement_ids=(@($u.requirement_ids)-join ' ; ');terminal_events=(@($u.acquisition_terminal_events)-join ' ; ');recorded_revision=$u.revision;recorded_status=$u.status;evidence_ids=(@($u.evidence_ids)-join ' ; ');finding_ids=(@($u.finding_ids)-join ' ; ');prior_assessor=$u.assessor;revision_scope='candidate-6ca153ca source hash verified; semantic owner/outcome review remains pending'}
 foreach($key in $expected.Keys){if([string]$r.$key -cne [string]$expected[$key]){$metadataErrors.Add("$($r.usage_id):$key")}}
 if(-not [string]::IsNullOrWhiteSpace($r.supplemental_candidate_evidence) -and -not (Test-Path (Join-Path $feature $r.supplemental_candidate_evidence))){$metadataErrors.Add("$($r.usage_id):missingSupplement")}
 foreach($field in @('reviewer_disposition','reviewed_candidate_source_and_test_hashes','assertion_by_applicable_terminal_outcome','uncovered_outcomes_or_runtime_gaps','inapplicability_rationale','reviewer_name_and_date')){if(-not [string]::IsNullOrWhiteSpace($r.$field)){$metadataErrors.Add("$($r.usage_id):reviewerField:$field")}}
}
$hash=(Get-FileHash $csvPath -Algorithm SHA256).Hash
"Candidate=$($inventory.commit) / $($inventory.tree)"
"Inventory files=$($inventory.files.Count); usages=$($inventory.usages.Count); worklist rows=$($rows.Count)"
"Unique rows=$($rows.Count-$duplicate.Count); missing=$($missing.Count); extra=$($extra.Count); source mismatches=$($sourceErrors.Count); metadata/link/reviewer errors=$($metadataErrors.Count)"
"Reviewer fields populated=0; worklist SHA-256=$hash"
if($rows.Count -ne $inventory.usages.Count -or $duplicate.Count -or $missing.Count -or $extra.Count -or $sourceErrors.Count -or $metadataErrors.Count){exit 1}
