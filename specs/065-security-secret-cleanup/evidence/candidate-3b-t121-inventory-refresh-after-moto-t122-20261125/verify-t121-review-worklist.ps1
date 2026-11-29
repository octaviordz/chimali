[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$RepositoryRoot)
$ErrorActionPreference='Stop'
$RepositoryRoot=[IO.Path]::GetFullPath($RepositoryRoot)
$feature=Join-Path $RepositoryRoot 'specs/065-security-secret-cleanup'
$inventoryPath=Join-Path $feature 'source-inventory.json'
$csvPath=Join-Path $feature 'evidence/t121-independent-review-worklist-candidate-3b349c-20261125.csv'
$inventory=Get-Content -LiteralPath $inventoryPath -Raw|ConvertFrom-Json
$rows=@(Import-Csv -LiteralPath $csvPath)
if($inventory.commit -cne '3b349c903db7fa495133d29e71d9ebc802980ef0' -or $inventory.tree -cne 'ea09d615a0386bf9ac4aef64b3356173d00e0774'){throw 'Source inventory is not bound to candidate 3b.'}
$usageMap=@{};foreach($usage in $inventory.usages){if($usageMap.ContainsKey($usage.usage_id)){throw "Duplicate inventory usage ID: $($usage.usage_id)"};$usageMap[$usage.usage_id]=$usage}
$fileMap=@{};foreach($file in $inventory.files){$fileMap[$file.path]=$file}
$duplicateRows=@($rows|Group-Object usage_id|Where-Object Count -ne 1)
$missing=@($inventory.usages|Where-Object {$_.usage_id -notin @($rows.usage_id)})
$extra=@($rows|Where-Object {$_.usage_id -notin $usageMap.Keys})
$sourceMismatch=[Collections.Generic.List[string]]::new()
$metadataMismatch=[Collections.Generic.List[string]]::new()
foreach($row in $rows){
 if(-not $usageMap.ContainsKey($row.usage_id)){continue}
 $usage=$usageMap[$row.usage_id]
 if($row.source_path -cne $usage.inventory_file -or -not $fileMap.ContainsKey($row.source_path) -or $row.candidate_source_sha256 -cne $fileMap[$row.source_path].sha256){$sourceMismatch.Add($row.usage_id);continue}
 $expected=[ordered]@{
  symbol=$usage.symbol
  application_owner=$usage.application_owner
  borrowers=(@($usage.borrowers) -join ' ; ')
  classification_ids=(@($usage.classification_ids) -join ' ; ')
  boundary_ids=(@($usage.boundary_ids) -join ' ; ')
  requirement_ids=(@($usage.requirement_ids) -join ' ; ')
  terminal_events=(@($usage.acquisition_terminal_events) -join ' ; ')
  recorded_revision=$usage.revision
  recorded_status=$usage.status
  evidence_ids=(@($usage.evidence_ids) -join ' ; ')
  finding_ids=(@($usage.finding_ids) -join ' ; ')
  prior_assessor=$usage.assessor
 }
 foreach($key in $expected.Keys){if([string]$row.$key -cne [string]$expected[$key]){$metadataMismatch.Add("$($row.usage_id):$key")}}
$supplementalMap=@{'U-KEY-DATASTORE-WRAPPER-OWNER-001'='evidence/t121-android-keystore-owner-outcome-candidate-3b349c-20261125.md';'U-KEY-DATASTORE-WRAPPER-DEVICE-TEST-001'='evidence/t121-android-keystore-owner-outcome-candidate-3b349c-20261125.md';'U-SEC065-FIDO-018-SETTINGS-KEY-TEST'='evidence/t121-fido-settings-keystore-cleanup-candidate-3b349c-api29-api35-20261125.md';'U-APP-FOREGROUND-SESSION-001'='evidence/t121-mainactivity-onstop-owner-cancellation-candidate-3b349c-api29-api35-20261125.md'}
$supplementalPath=if($supplementalMap.ContainsKey($row.usage_id)){$supplementalMap[$row.usage_id]}else{''}
$expectedScope=if($usage.revision -match [regex]::Escape($inventory.commit)){'candidate-3b revision recorded; semantic outcome still requires independent assessment'}elseif($supplementalPath){'historical inventory assessment revision; candidate-3b supplemental evidence recorded; independent review pending'}else{'historical revision; candidate-3b outcome evidence absent unless independently re-established'}
if($row.revision_scope -cne $expectedScope){$metadataMismatch.Add("$($row.usage_id):revision_scope")}
if($row.supplemental_candidate_evidence -cne $supplementalPath){$metadataMismatch.Add("$($row.usage_id):supplemental_candidate_evidence")}
}
$reviewFields=@('reviewer_disposition','reviewed_candidate_source_and_test_hashes','assertion_by_applicable_terminal_outcome','uncovered_outcomes_or_runtime_gaps','inapplicability_rationale','reviewer_name_and_date')
$filled=0;foreach($field in $reviewFields){$filled+=@($rows|Where-Object {-not [string]::IsNullOrWhiteSpace($_.$field)}).Count}
$candidateCount=@($inventory.usages|Where-Object { $_.revision -match [regex]::Escape($inventory.commit) }).Count
$supplementalCount=@($rows|Where-Object {-not [string]::IsNullOrWhiteSpace($_.supplemental_candidate_evidence)}).Count
$historicalCount=$inventory.usages.Count-$candidateCount
$inventoryHash=(Get-FileHash -LiteralPath $inventoryPath -Algorithm SHA256).Hash
$csvHash=(Get-FileHash -LiteralPath $csvPath -Algorithm SHA256).Hash
@(
 "Candidate commit=$($inventory.commit)"
 "Candidate tree=$($inventory.tree)"
 "Inventory SHA-256=$inventoryHash"
 "Worklist SHA-256=$csvHash"
  "Rows with candidate supplemental evidence=$supplementalCount"
 "Inventory usages=$($inventory.usages.Count); worklist rows=$($rows.Count)"
 "Candidate-revision rows=$candidateCount; historical-revision rows=$historicalCount"
 "Duplicate worklist IDs=$($duplicateRows.Count); missing usages=$($missing.Count); extra usages=$($extra.Count)"
 "Source path/hash mismatches=$($sourceMismatch.Count); copied metadata mismatches=$($metadataMismatch.Count)"
 "Nonblank reviewer fields=$filled"
) | Write-Output
if($rows.Count -ne $inventory.usages.Count -or $duplicateRows.Count -or $missing.Count -or $extra.Count -or $sourceMismatch.Count -or $metadataMismatch.Count -or $filled -or $supplementalCount -ne 4){exit 1}
