[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$CandidateRoot,
    [Parameter(Mandatory=$true)][string]$CandidateRevision,
    [Parameter(Mandatory=$true)][string]$CandidateTree,
    [Parameter(Mandatory=$true)][string]$EvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$PriorGapCrosswalk
)
$ErrorActionPreference='Stop'
$candidate=[IO.Path]::GetFullPath($CandidateRoot);$evidence=[IO.Path]::GetFullPath($EvidenceDirectory)
if((& git -C $candidate rev-parse HEAD).Trim() -cne $CandidateRevision -or (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $CandidateTree -or @(& git -C $candidate status --porcelain).Count -ne 0){throw 'Frozen candidate identity/cleanliness mismatch.'}
$inventory=Get-Content (Join-Path $evidence 'source-inventory.json') -Raw|ConvertFrom-Json -Depth 100
if($inventory.commit -cne $CandidateRevision -or $inventory.tree -cne $CandidateTree){throw 'Sidecar inventory candidate binding mismatch.'}
$prior=@(Import-Csv -LiteralPath $PriorGapCrosswalk|Where-Object{$_.historical_gap_status -eq 'Still explicitly requires candidate-e4 outcome re-execution'})
$rows=@(Import-Csv (Join-Path $evidence 't121-e703-historical-gap-test-execution-map.csv'))
if($prior.Count -ne 347 -or $rows.Count -ne 347){throw "Expected 347 unresolved gap rows; found prior=$($prior.Count), map=$($rows.Count)."}
$priorIds=@($prior|ForEach-Object{[string]$_.usage_id}|Sort-Object);$rowIds=@($rows|ForEach-Object{[string]$_.usage_id}|Sort-Object)
if(($priorIds -join "`n") -cne ($rowIds -join "`n")){throw 'Historical usage ID sets differ.'}
$usageMap=@{};foreach($u in $inventory.usages){$usageMap[[string]$u.usage_id]=$u};$fileMap=@{};foreach($f in $inventory.files){$fileMap[[string]$f.path]=$f}
$suiteMap=@{};foreach($file in Get-ChildItem $evidence -File -Filter 'TEST-*.xml'){try{$doc=[xml](Get-Content $file.FullName -Raw);foreach($suite in @($doc.SelectNodes('//testsuite'))){$name=$suite.GetAttribute('name');if($suiteMap.ContainsKey($name)){throw "Duplicate suite XML name: $name"};$suiteMap[$name]=$suite}}catch{if($_.Exception.Message -like 'Duplicate suite XML name:*'){throw}}}
$testSource=[Collections.Generic.List[object]]::new();$direct=[Collections.Generic.List[object]]::new();$nonTest=[Collections.Generic.List[object]]::new();$uniqueSuites=[Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal);$suiteCaseCount=0
foreach($row in $rows){$id=[string]$row.usage_id;if(!$usageMap.ContainsKey($id)){throw "Current candidate inventory lacks $id"};$usage=$usageMap[$id];$path=[string]$row.candidate_source_path;if($usage.inventory_file -cne $path -or $path -cne [string]($prior|Where-Object{$_.usage_id -ceq $id}|Select-Object -First 1).source_path){throw "Source path mismatch for $id"};if(!$fileMap.ContainsKey($path) -or $fileMap[$path].sha256 -cne [string]$row.candidate_source_sha256){throw "Candidate source hash mismatch for $id"}
    $isTest=($path -match '(^|/)src/[^/]*(test|Test)[^/]*/');if(($row.source_kind -eq 'test-source') -ne $isTest){throw "Source-kind classification mismatch for $id"};if($isTest){$testSource.Add($row)}else{$nonTest.Add($row)}
    $suites=@([string]$row.direct_matching_suites -split '; '|Where-Object{$_});$reports=@([string]$row.retained_report_files -split '; '|Where-Object{$_});$hashes=@([string]$row.retained_report_sha256 -split '; '|Where-Object{$_});if(($suites.Count -eq 0) -ne ($reports.Count -eq 0)){throw "Suite/report linkage mismatch for $id"};if($suites.Count){$direct.Add($row);foreach($suiteName in $suites){if(!$suiteMap.ContainsKey($suiteName)){throw "Mapped suite absent from retained XML: $suiteName"};$suite=$suiteMap[$suiteName];if([int]$suite.GetAttribute('failures') -ne 0 -or [int]$suite.GetAttribute('errors') -ne 0 -or [int]$suite.GetAttribute('skipped') -ne 0){throw "Mapped suite is not all-pass: $suiteName"};if($uniqueSuites.Add($suiteName)){$suiteCaseCount += [int]$suite.GetAttribute('tests')}}}
    foreach($reportName in $reports){$reportPath=Join-Path $evidence $reportName;if(!(Test-Path -LiteralPath $reportPath)){throw "Retained report absent: $reportName"};$actual=(Get-FileHash $reportPath -Algorithm SHA256).Hash.ToLowerInvariant();if($actual -notin $hashes){throw "Retained report SHA not pinned for $id / $reportName"}}
}
if($testSource.Count -ne 67 -or $direct.Count -ne 25 -or $nonTest.Count -ne 280 -or $testSource.Count-$direct.Count -ne 42 -or $uniqueSuites.Count -ne 24 -or $suiteCaseCount -ne 75){throw "Summary totals differ: testSource=$($testSource.Count); direct=$($direct.Count); nonTest=$($nonTest.Count); suites=$($uniqueSuites.Count); tests=$suiteCaseCount"}
"PASS candidate=$CandidateRevision tree=$CandidateTree; unresolved IDs=347 exact; source paths and current hashes=347 exact; test-source rows=67; direct suite matches=25; unmatched test-source rows=42; non-test rows=280; unique suites=24; passing cases=75; retained report/source pins verified; mapped failures/errors/skips=0."