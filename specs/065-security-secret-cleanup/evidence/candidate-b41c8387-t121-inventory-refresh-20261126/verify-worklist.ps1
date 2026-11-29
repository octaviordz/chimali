[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][string]$RepositoryRoot,
 [Parameter(Mandatory=$true)][string]$CandidateRoot
)
$ErrorActionPreference='Stop'
$repository=[IO.Path]::GetFullPath($RepositoryRoot)
$candidate=[IO.Path]::GetFullPath($CandidateRoot)
$feature=Join-Path $repository 'specs/065-security-secret-cleanup'
$inventory=Get-Content (Join-Path $feature 'source-inventory.json') -Raw|ConvertFrom-Json
$commit='b41c83873dc8d0757b7c63cdc245e6c86aa46e50'
$tree='ee52684caf24655f8609de90aecf211e3bad02a4'
$worklistPath=Join-Path $feature 'evidence/t121-independent-review-worklist-candidate-b41c8387-20261126.csv'
$subsetPath=Join-Path $feature 'evidence/t121-boundary-applicability-review-candidate-b41c8387-20261126.csv'
$rows=@(Import-Csv $worklistPath);$subset=@(Import-Csv $subsetPath)
if($inventory.commit -cne $commit -or $inventory.tree -cne $tree){throw 'Inventory candidate identity mismatch.'}
if((& git -C $candidate rev-parse HEAD).Trim() -cne $commit -or (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $tree){throw 'Candidate worktree identity mismatch.'}
if(@(& git -C $candidate status --porcelain).Count -gt 0){throw 'Candidate worktree is dirty.'}
$fileMap=@{};foreach($f in $inventory.files){if($fileMap.ContainsKey($f.path)){throw "Duplicate inventory file $($f.path)"};$fileMap[$f.path]=$f}
$usageMap=@{};$linkErrors=[Collections.Generic.List[string]]::new();foreach($u in $inventory.usages){if($usageMap.ContainsKey($u.usage_id)){throw "Duplicate usage $($u.usage_id)"};$usageMap[$u.usage_id]=$u;if(-not $fileMap.ContainsKey($u.inventory_file) -or $u.usage_id -notin $fileMap[$u.inventory_file].usage_ids){$linkErrors.Add($u.usage_id)}}
foreach($f in $inventory.files){foreach($id in $f.usage_ids){if(-not $usageMap.ContainsKey($id) -or $usageMap[$id].inventory_file -cne $f.path){$linkErrors.Add("$($f.path):$id")}}}
$hashErrors=[Collections.Generic.List[string]]::new();foreach($f in $inventory.files){$path=Join-Path $candidate $f.path.Replace('/',[IO.Path]::DirectorySeparatorChar);if(-not(Test-Path -LiteralPath $path -PathType Leaf)){$hashErrors.Add("missing:$($f.path)");continue};if((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ine $f.sha256){$hashErrors.Add("hash:$($f.path)")}}
$duplicates=@($rows|Group-Object usage_id|Where-Object Count -ne 1)
$missing=@($inventory.usages|Where-Object{$_.usage_id -notin @($rows.usage_id)})
$extra=@($rows|Where-Object{$_.usage_id -notin $usageMap.Keys})
$metadataErrors=[Collections.Generic.List[string]]::new();$scope='candidate-b41c8387 source hash verified; independent semantic owner/outcome review pending'
foreach($r in $rows){if(-not $usageMap.ContainsKey($r.usage_id)){continue};$u=$usageMap[$r.usage_id];$f=$fileMap[$u.inventory_file]
 if($r.source_path -cne $u.inventory_file -or $r.candidate_source_sha256 -cne $f.sha256){$metadataErrors.Add("source:$($r.usage_id)")}
 $expected=[ordered]@{symbol=$u.symbol;application_owner=$u.application_owner;borrowers=(@($u.borrowers)-join ' ; ');classification_ids=(@($u.classification_ids)-join ' ; ');boundary_ids=(@($u.boundary_ids)-join ' ; ');requirement_ids=(@($u.requirement_ids)-join ' ; ');terminal_events=(@($u.acquisition_terminal_events)-join ' ; ');recorded_revision=$u.revision;recorded_status=$u.status;evidence_ids=(@($u.evidence_ids)-join ' ; ');finding_ids=(@($u.finding_ids)-join ' ; ');prior_assessor=$u.assessor;revision_scope=$scope}
 foreach($k in $expected.Keys){if([string]$r.$k -cne [string]$expected[$k]){$metadataErrors.Add("$($r.usage_id):$k")}}
 if(-not [string]::IsNullOrWhiteSpace($r.supplemental_candidate_evidence) -and -not (Test-Path (Join-Path $feature $r.supplemental_candidate_evidence))){$metadataErrors.Add("supplement:$($r.usage_id)")}
 foreach($k in @('reviewer_disposition','reviewed_candidate_source_and_test_hashes','assertion_by_applicable_terminal_outcome','uncovered_outcomes_or_runtime_gaps','inapplicability_rationale','reviewer_name_and_date')){if(-not [string]::IsNullOrWhiteSpace($r.$k)){$metadataErrors.Add("reviewer-field:$($r.usage_id):$k")}}
}
$expectedSubset=@($rows|Where-Object{[string]::IsNullOrWhiteSpace($_.boundary_ids)})
$subsetErrors=[Collections.Generic.List[string]]::new();$seen=[Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach($r in $subset){if(-not $seen.Add($r.usage_id)){$subsetErrors.Add("duplicate:$($r.usage_id)");continue};$source=$rows|Where-Object usage_id -CEQ $r.usage_id|Select-Object -First 1;if(-not $source){$subsetErrors.Add("unknown:$($r.usage_id)");continue};foreach($k in @('source_path','candidate_source_sha256','classification_ids','boundary_ids','terminal_events','revision_scope','recorded_revision','recorded_status','evidence_ids','finding_ids')){if($r.$k -cne $source.$k){$subsetErrors.Add("copy:$($r.usage_id):$k")}};if(-not [string]::IsNullOrWhiteSpace($r.boundary_ids)){$subsetErrors.Add("nonblank-boundary:$($r.usage_id)")};foreach($k in @('reviewer_disposition','reviewed_candidate_source_and_test_hashes','assertion_by_applicable_terminal_outcome','uncovered_outcomes_or_runtime_gaps','inapplicability_rationale','reviewer_name_and_date')){if(-not [string]::IsNullOrWhiteSpace($r.$k)){$subsetErrors.Add("reviewer-field:$($r.usage_id):$k")}}}
$missingSubset=@($expectedSubset|Where-Object{$_.usage_id -notin @($subset.usage_id)})
$indexHash=(Get-FileHash (Join-Path $feature 'source-inventory.json') -Algorithm SHA256).Hash
$workHash=(Get-FileHash $worklistPath -Algorithm SHA256).Hash
$subsetHash=(Get-FileHash $subsetPath -Algorithm SHA256).Hash
"Candidate=$commit / $tree"
"Inventory files=$($inventory.files.Count); usages=$($inventory.usages.Count); missing/hash errors=$($hashErrors.Count); bidirectional link errors=$($linkErrors.Count)"
"Worklist rows=$($rows.Count); duplicate=$($duplicates.Count); missing=$($missing.Count); extra=$($extra.Count); metadata/reviewer errors=$($metadataErrors.Count)"
"Blank-boundary expected=$($expectedSubset.Count); subset=$($subset.Count); missing=$($missingSubset.Count); subset errors=$($subsetErrors.Count)"
"Reviewer fields populated=0"
"Inventory SHA-256=$indexHash"
"Worklist SHA-256=$workHash"
"Boundary subset SHA-256=$subsetHash"
if($hashErrors.Count -or $linkErrors.Count -or $rows.Count -ne $inventory.usages.Count -or $duplicates.Count -or $missing.Count -or $extra.Count -or $metadataErrors.Count -or $subset.Count -ne $expectedSubset.Count -or $missingSubset.Count -or $subsetErrors.Count){exit 1}
