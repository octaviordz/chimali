[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$CandidateRoot,
    [Parameter(Mandatory=$true)][string]$CandidateRevision,
    [Parameter(Mandatory=$true)][string]$CandidateTree,
    [Parameter(Mandatory=$true)][string]$EvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$PriorGapCrosswalk,
    [Parameter(Mandatory=$true)][string]$BundleRoot,
    [Parameter(Mandatory=$true)][string]$ReportRoot,
    [Parameter(Mandatory=$true)][string]$CandidateRunId,
    [Parameter(Mandatory=$true)][string]$BundleSha256
)
$ErrorActionPreference='Stop'
$candidate=[IO.Path]::GetFullPath($CandidateRoot);$evidence=[IO.Path]::GetFullPath($EvidenceDirectory);$bundle=[IO.Path]::GetFullPath($BundleRoot);$reports=[IO.Path]::GetFullPath($ReportRoot)
if((& git -C $candidate rev-parse HEAD).Trim() -cne $CandidateRevision -or (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $CandidateTree -or @(& git -C $candidate status --porcelain).Count -ne 0){throw 'Frozen candidate identity/cleanliness mismatch.'}
if($BundleSha256 -notmatch '^[0-9a-f]{64}$'){throw 'BundleSha256 must be a lowercase SHA-256 digest.'}
$run=Get-Content (Join-Path $evidence 'evidence-id-report-link-generation.json') -Raw|ConvertFrom-Json
if($run.candidate_commit -cne $CandidateRevision -or $run.candidate_tree -cne $CandidateTree -or $run.candidate_run_id -cne $CandidateRunId -or $run.candidate_bundle_sha256 -cne $BundleSha256 -or $run.candidate_bundle_root -cne $bundle -or $run.report_directory -cne $reports){throw 'Generated map candidate/run/bundle pin mismatch.'}
$inventory=Get-Content (Join-Path $evidence 'source-inventory.json') -Raw|ConvertFrom-Json -Depth 100
if($inventory.commit -cne $CandidateRevision -or $inventory.tree -cne $CandidateTree){throw 'Inventory candidate binding mismatch.'}
$openGaps=@(Import-Csv -LiteralPath $PriorGapCrosswalk|Where-Object{$_.historical_gap_status -eq 'Still explicitly requires candidate-e4 outcome re-execution'})
if($openGaps.Count -ne 347){throw "Expected 347 unresolved historical gaps; found $($openGaps.Count)."}
$usageMap=@{};foreach($u in $inventory.usages){$usageMap[[string]$u.usage_id]=$u}
$fileMap=@{};foreach($f in $inventory.files){$fileMap[[string]$f.path]=$f}
$suiteRows=@(Import-Csv -LiteralPath (Join-Path $evidence 't121-e703-candidate-run-test-suite-report-index.csv'))
$suiteMap=@{};foreach($s in $suiteRows){if($suiteMap.ContainsKey([string]$s.suite_name)){throw "Duplicate suite in report index: $($s.suite_name)"};$suiteMap[[string]$s.suite_name]=$s}
if($suiteRows.Count -ne 297 -or ($suiteRows|Measure-Object {[int]$_.tests} -Sum).Sum -ne 1902 -or @($suiteRows|Select-Object -ExpandProperty report_path -Unique).Count -ne 266){throw 'Full capture report/suite/test totals do not match.'}
foreach($suite in $suiteRows){if([int]$suite.failures -ne 0 -or [int]$suite.errors -ne 0 -or [int]$suite.skipped -ne 0){throw "Non-passing indexed suite: $($suite.suite_name)"};$path=Join-Path $bundle ([string]$suite.report_path).Replace('/',[IO.Path]::DirectorySeparatorChar);if(!(Test-Path -LiteralPath $path -PathType Leaf)){throw "Indexed report is missing: $($suite.report_path)"};if((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$suite.report_sha256){throw "Report digest mismatch: $($suite.report_path)"}}
$map=@(Import-Csv -LiteralPath (Join-Path $evidence 't121-e703-historical-gap-evidence-id-report-links.csv'))
foreach($row in $map){
    $id=[string]$row.usage_id;if(!$usageMap.ContainsKey($id)){throw "Unknown usage ID: $id"};$u=$usageMap[$id];$path=[string]$row.candidate_source_path
    if($u.inventory_file -cne $path -or !$fileMap.ContainsKey($path) -or [string]$fileMap[$path].sha256 -cne [string]$row.candidate_source_sha256){throw "Usage/source hash mismatch for $id"}
    $candidatePath=Join-Path $candidate $path.Replace('/',[IO.Path]::DirectorySeparatorChar);if((Get-FileHash -LiteralPath $candidatePath -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$row.candidate_source_sha256){throw "Frozen source hash mismatch for $id"}
    $suiteName=[string]$row.matched_suite;if(!$suiteMap.ContainsKey($suiteName)){throw "Map suite missing from report index: $suiteName"};$suite=$suiteMap[$suiteName]
    if([string]$suite.report_path -cne [string]$row.report_path -or [string]$suite.report_sha256 -cne [string]$row.report_sha256 -or [int]$suite.tests -ne [int]$row.suite_tests){throw "Map/index linkage mismatch for $id / $suiteName"}
    if([string]$row.match_rule -cne 'Exact suite simple-name token in recorded evidence_id'){throw "Unexpected match rule for $id"}
    $simple=($suiteName -split '\.')[-1];$pattern='(?i)(?<![A-Za-z0-9_])'+[regex]::Escape($simple)+'(?:Test|Tests)?(?![A-Za-z0-9_])'
    $evidence=@($u.evidence_ids|ForEach-Object{[string]$_});$refs=@([string]$row.evidence_id_reference -split ' \| ')
    if(!$refs.Count -or @($refs|Where-Object{$_ -notin $evidence -or $_ -notmatch $pattern}).Count){throw "Evidence ID does not exactly justify map link for $id / $suiteName"}
    if([string]$row.result_scope -notmatch '^Current candidate suite execution mapped through a recorded evidence_id;'){throw "Overstated result scope for $id"}
}
$mappedUsages=@($map|Select-Object -ExpandProperty usage_id -Unique).Count;$mappedSuites=@($map|Select-Object -ExpandProperty matched_suite -Unique).Count;$uniqueCases=0;foreach($name in @($map|Select-Object -ExpandProperty matched_suite -Unique)){$uniqueCases += [int]$suiteMap[$name].tests}
if($map.Count -ne 102 -or $mappedUsages -ne 85 -or $mappedSuites -ne 65 -or $uniqueCases -ne 687 -or [int]$run.report_files -ne 266 -or [int]$run.suites -ne 297 -or [int]$run.tests -ne 1902){throw "Expected summary mismatch: links=$($map.Count), usages=$mappedUsages, suites=$mappedSuites, mappedCases=$uniqueCases, reports=$($run.report_files)."}
"PASS candidate=$CandidateRevision run=$CandidateRunId; indexed report files=$($run.report_files), suites=297, passing tests=1902; unresolved historical gaps=347; exact evidence-id-linked usage rows=$mappedUsages via $mappedSuites suites / $uniqueCases unique test cases; report hashes, source pins, evidence references, and execution-only scope verified. No semantic gaps are closed."
