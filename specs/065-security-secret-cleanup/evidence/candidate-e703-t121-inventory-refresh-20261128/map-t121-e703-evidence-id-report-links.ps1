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
$candidate=[IO.Path]::GetFullPath($CandidateRoot)
$evidence=[IO.Path]::GetFullPath($EvidenceDirectory)
$bundle=[IO.Path]::GetFullPath($BundleRoot)
$reports=[IO.Path]::GetFullPath($ReportRoot)
if((& git -C $candidate rev-parse HEAD).Trim() -cne $CandidateRevision -or (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $CandidateTree -or @(& git -C $candidate status --porcelain).Count -ne 0){throw 'Frozen candidate identity/cleanliness mismatch.'}
if($BundleSha256 -notmatch '^[0-9a-f]{64}$'){throw 'BundleSha256 must be a lowercase SHA-256 digest.'}
if(!(Test-Path -LiteralPath $bundle -PathType Container) -or !(Test-Path -LiteralPath $reports -PathType Container)){throw 'Candidate capture bundle or reports directory is missing.'}

$inventory=Get-Content (Join-Path $evidence 'source-inventory.json') -Raw|ConvertFrom-Json -Depth 100
if($inventory.commit -cne $CandidateRevision -or $inventory.tree -cne $CandidateTree){throw 'Inventory candidate binding mismatch.'}
$openGaps=@(Import-Csv -LiteralPath $PriorGapCrosswalk|Where-Object{$_.historical_gap_status -eq 'Still explicitly requires candidate-e4 outcome re-execution'})
if($openGaps.Count -ne 347){throw "Expected 347 unresolved historical gaps; found $($openGaps.Count)."}
$usageMap=@{};foreach($u in $inventory.usages){$usageMap[[string]$u.usage_id]=$u}
$fileMap=@{};foreach($f in $inventory.files){$fileMap[[string]$f.path]=$f}

$suiteByName=@{}
$reportFiles=@(Get-ChildItem -LiteralPath $reports -Recurse -File -Filter 'TEST-*.xml'|Sort-Object FullName)
$reportRecords=@{}
foreach($file in $reportFiles){
    [xml]$doc=Get-Content -LiteralPath $file.FullName -Raw
    $relative=$file.FullName.Substring($bundle.Length).TrimStart('\','/').Replace('\','/')
    $digest=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $reportRecords[$file.FullName]=[pscustomobject]@{Path=$relative;Sha256=$digest}
    foreach($suite in @($doc.SelectNodes('//testsuite'))){
        $name=$suite.GetAttribute('name')
        if([string]::IsNullOrWhiteSpace($name) -or $suiteByName.ContainsKey($name)){throw "Missing or duplicate suite name: $name"}
        $record=[pscustomobject]@{
            suite_name=$name
            tests=[int]$suite.GetAttribute('tests')
            failures=[int]$suite.GetAttribute('failures')
            errors=[int]$suite.GetAttribute('errors')
            skipped=[int]$suite.GetAttribute('skipped')
            report_path=$reportRecords[$file.FullName].Path
            report_sha256=$digest
            _report_full_path=$file.FullName
        }
        $suiteByName[$name]=$record
    }
}
if($suiteByName.Count -ne 297){throw "Expected 297 captured suites; found $($suiteByName.Count)."}
$totalTests=($suiteByName.Values|Measure-Object -Property tests -Sum).Sum
if($totalTests -ne 1902){throw "Expected 1902 captured tests; found $totalTests."}
foreach($suite in $suiteByName.Values){if($suite.failures -ne 0 -or $suite.errors -ne 0 -or $suite.skipped -ne 0){throw "Candidate capture suite is not all-pass: $($suite.suite_name)"}}

$links=[Collections.Generic.List[object]]::new()
foreach($gap in $openGaps){
    $id=[string]$gap.usage_id
    if(!$usageMap.ContainsKey($id)){throw "Candidate inventory lacks historical usage $id"}
    $usage=$usageMap[$id]
    $path=[string]$usage.inventory_file
    if($path -cne [string]$gap.source_path -or !$fileMap.ContainsKey($path)){throw "Candidate source path mismatch for $id"}
    $sourceHash=[string]$fileMap[$path].sha256
    $candidatePath=Join-Path $candidate $path.Replace('/',[IO.Path]::DirectorySeparatorChar)
    if(!(Test-Path -LiteralPath $candidatePath -PathType Leaf) -or (Get-FileHash -LiteralPath $candidatePath -Algorithm SHA256).Hash.ToLowerInvariant() -cne $sourceHash){throw "Candidate-e703 source hash mismatch for $id"}
    $refs=@($usage.evidence_ids|ForEach-Object{[string]$_})
    foreach($suite in $suiteByName.Values){
        $simple=($suite.suite_name -split '\.')[-1]
        $pattern='(?i)(?<![A-Za-z0-9_])'+[regex]::Escape($simple)+'(?:Test|Tests)?(?![A-Za-z0-9_])'
        $matchingRefs=@($refs|Where-Object{$_ -match $pattern})
        if($matchingRefs.Count){
            $links.Add([pscustomobject]@{
                usage_id=$id
                candidate_source_path=$path
                candidate_source_sha256=$sourceHash
                evidence_id_reference=($matchingRefs -join ' | ')
                match_rule='Exact suite simple-name token in recorded evidence_id'
                matched_suite=$suite.suite_name
                suite_tests=$suite.tests
                suite_failures=$suite.failures
                suite_errors=$suite.errors
                suite_skipped=$suite.skipped
                report_path=$suite.report_path
                report_sha256=$suite.report_sha256
                result_scope='Current candidate suite execution mapped through a recorded evidence_id; does not prove assertion adequacy or close owner/outcome gaps'
            })
        }
    }
}
$mappedUsageCount=@($links|Select-Object -ExpandProperty usage_id -Unique).Count
$uniqueSuiteCount=@($links|Select-Object -ExpandProperty matched_suite -Unique).Count
$uniqueCases=0;foreach($name in @($links|Select-Object -ExpandProperty matched_suite -Unique)){$uniqueCases += [int]$suiteByName[$name].tests}
if($mappedUsageCount -ne 85 -or $uniqueSuiteCount -ne 65 -or $uniqueCases -ne 687){throw "Evidence-link totals differ: rows=$($links.Count), usages=$mappedUsageCount, suites=$uniqueSuiteCount, uniqueCases=$uniqueCases."}

$mapPath=Join-Path $evidence 't121-e703-historical-gap-evidence-id-report-links.csv'
$indexPath=Join-Path $evidence 't121-e703-candidate-run-test-suite-report-index.csv'
$links|Sort-Object usage_id,matched_suite|Export-Csv -LiteralPath $mapPath -NoTypeInformation -Encoding utf8
$suiteByName.Values|Select-Object suite_name,tests,failures,errors,skipped,report_path,report_sha256|Sort-Object suite_name|Export-Csv -LiteralPath $indexPath -NoTypeInformation -Encoding utf8
$linkRun=[pscustomobject]@{
    candidate_commit=$CandidateRevision
    candidate_tree=$CandidateTree
    candidate_run_id=$CandidateRunId
    candidate_bundle_sha256=$BundleSha256
    candidate_bundle_root=$bundle
    report_directory=$reports
    report_files=$reportRecords.Count
    suites=$suiteByName.Count
    tests=$totalTests
    failures=0
    errors=0
    skipped=0
    unresolved_gap_rows=$openGaps.Count
    mapped_usage_rows=$mappedUsageCount
    mapped_suite_count=$uniqueSuiteCount
    unique_mapped_test_cases=$uniqueCases
    mapping_semantics='Evidence-id reference to suite execution only; no semantic outcome, independent review, or historical gap is closed.'
}
$linkRun|ConvertTo-Json -Depth 5|Set-Content -LiteralPath (Join-Path $evidence 'evidence-id-report-link-generation.json') -Encoding utf8
"PASS candidate=$CandidateRevision run=$CandidateRunId reports=$($reportRecords.Count) suites=$($suiteByName.Count) tests=$totalTests; unresolved historical gaps=$($openGaps.Count); evidence-id mapped usage rows=$mappedUsageCount; mapped suites=$uniqueSuiteCount; unique mapped test cases=$uniqueCases; all captured suites pass. Mapping is execution-only."
