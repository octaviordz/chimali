[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$CandidateE4Root,
    [Parameter(Mandatory=$true)][string]$CandidateRoot,
    [Parameter(Mandatory=$true)][string]$EvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$BundleRoot,
    [Parameter(Mandatory=$true)][string]$DirectLogcatEvidenceDirectory
)
$ErrorActionPreference='Stop'
$candidateE4=[IO.Path]::GetFullPath($CandidateE4Root);$candidate=[IO.Path]::GetFullPath($CandidateRoot);$evidence=[IO.Path]::GetFullPath($EvidenceDirectory);$bundle=[IO.Path]::GetFullPath($BundleRoot);$direct=[IO.Path]::GetFullPath($DirectLogcatEvidenceDirectory)
$revision='e70363d947cf8245d59dd750fe6294daf93f0a21';$tree='b747e9416aa3f8e4b15e1e7a47862649e86e01f6'
if((& git -C $candidateE4 rev-parse HEAD).Trim() -cne 'e4c64e947bc9d06740c30068d764570d536a2a39' -or @(& git -C $candidateE4 status --porcelain).Count -ne 0){throw 'Reviewed candidate-e4 checkout identity/cleanliness mismatch.'}
if((& git -C $candidate rev-parse HEAD).Trim() -cne $revision -or (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $tree -or @(& git -C $candidate status --porcelain).Count -ne 0){throw 'Frozen candidate identity/cleanliness mismatch.'}
$inventory=Get-Content (Join-Path $evidence 'source-inventory.json') -Raw|ConvertFrom-Json -Depth 100
if($inventory.commit -cne $revision -or $inventory.tree -cne $tree){throw 'Inventory candidate binding mismatch.'}
$usageMap=@{};foreach($u in $inventory.usages){$usageMap[[string]$u.usage_id]=$u};$fileMap=@{};foreach($f in $inventory.files){$fileMap[[string]$f.path]=$f}
$suiteRows=@(Import-Csv (Join-Path $evidence 't121-e703-candidate-run-test-suite-report-index.csv'));$suiteMap=@{};foreach($s in $suiteRows){$suiteMap[[string]$s.suite_name]=$s}
$delta=@(Import-Csv (Join-Path $evidence 't121-e703-review-delta.csv'));if($delta.Count -ne 17){throw "Expected 17 changed/new usage rows; found $($delta.Count)."}
$directPins=Get-Content -LiteralPath (Join-Path $direct 'source-hashes.json') -Raw|ConvertFrom-Json
$links=[Collections.Generic.List[object]]::new()
foreach($row in $delta){
    $id=[string]$row.usage_id;if(!$usageMap.ContainsKey($id)){throw "Delta usage missing from candidate inventory: $id"};$usage=$usageMap[$id];$path=[string]$usage.inventory_file
    if($path -cne [string]$row.source_path -or !$fileMap.ContainsKey($path) -or [string]$fileMap[$path].sha256 -cne [string]$row.candidate_e703_source_sha256){throw "Delta source path/hash differs from inventory: $id"}
    $sourcePath=Join-Path $candidate $path.Replace('/',[IO.Path]::DirectorySeparatorChar);if((Get-FileHash $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$row.candidate_e703_source_sha256){throw "Candidate source file hash mismatch: $id"}
    $e4Path=Join-Path $candidateE4 $path.Replace('/',[IO.Path]::DirectorySeparatorChar)
    if([string]::IsNullOrWhiteSpace([string]$row.prior_e4_source_sha256)){if(Test-Path -LiteralPath $e4Path){throw "New usage source unexpectedly exists in e4: $id"}}
    elseif(!(Test-Path -LiteralPath $e4Path -PathType Leaf) -or (Get-FileHash $e4Path -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$row.prior_e4_source_sha256){throw "Prior e4 source hash mismatch: $id"}
    $matched=[Collections.Generic.List[object]]::new();$isTest=($path -match '(^|/)src/[^/]*(test|Test)[^/]*/')
    if($isTest){$base=[IO.Path]::GetFileNameWithoutExtension($path);foreach($suite in $suiteRows){$simple=($suite.suite_name -split '\.')[-1];if($simple -ceq $base){$matched.Add([pscustomobject]@{suite=$suite;basis='Exact test-source filename to JUnit suite simple-name match'})}}}
    else{
        $refs=@($usage.evidence_ids|ForEach-Object{[string]$_});foreach($suite in $suiteRows){$simple=($suite.suite_name -split '\.')[-1];$pattern='(?i)(?<![A-Za-z0-9_])'+[regex]::Escape($simple)+'(?:Test|Tests)?(?![A-Za-z0-9_])';$matchedEvidenceRefs=@($refs|Where-Object{$_ -match $pattern});if($matchedEvidenceRefs.Count){$matched.Add([pscustomobject]@{suite=$suite;basis='Exact suite simple-name token in recorded evidence_id: '+($matchedEvidenceRefs -join ' | ')})}}
    }
    if($path -ceq 'app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt'){
        $pin=$directPins|Where-Object{$_.path -ceq $path}|Select-Object -First 1;$logPath=Join-Path $direct 'diagnosticrelease-instrumentation.txt';$log=Get-Content $logPath -Raw
        if(!$pin -or [string]$pin.sha256 -cne $row.candidate_e703_source_sha256 -or $log -notmatch 'OK \(1 test\)'){throw 'Direct Logcat diagnosticRelease source/output pin mismatch.'}
        $sha=(Get-FileHash $logPath -Algorithm SHA256).Hash.ToLowerInvariant()
        $directResult=[pscustomobject]@{suite='com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest';tests=1;failures=0;errors=0;skipped=0;report_path='candidate-e703-t122-direct-logcat-api35-20261128/diagnosticrelease-instrumentation.txt';report_sha256=$sha}
        $links.Add([pscustomobject]@{usage_id=$id;candidate_source_path=$path;candidate_source_sha256=$row.candidate_e703_source_sha256;prior_e4_source_sha256=$row.prior_e4_source_sha256;prior_e4_reviewer_disposition=$row.prior_e4_reviewer_disposition;candidate_e703_review_status=$row.candidate_e703_review_status;match_basis='Exact-candidate e703 diagnosticRelease probe; source-hash pinned';matched_suite=$directResult.suite;suite_tests=1;suite_failures=0;suite_errors=0;suite_skipped=0;report_path=$directResult.report_path;report_sha256=$directResult.report_sha256;execution_scope='Isolated diagnosticRelease API35 direct-Logcat probe; synthetic markers only; development-signed build; no independent disposition'})
    }
    foreach($hit in $matched){$suite=$hit.suite;if([int]$suite.failures -ne 0 -or [int]$suite.errors -ne 0 -or [int]$suite.skipped -ne 0){throw "Mapped suite is not passing: $($suite.suite_name)"};$reportPath=Join-Path $bundle ([string]$suite.report_path).Replace('/',[IO.Path]::DirectorySeparatorChar);if(!(Test-Path -LiteralPath $reportPath) -or (Get-FileHash $reportPath -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$suite.report_sha256){throw "Full-run report hash mismatch: $($suite.suite_name)"};$links.Add([pscustomobject]@{usage_id=$id;candidate_source_path=$path;candidate_source_sha256=$row.candidate_e703_source_sha256;prior_e4_source_sha256=$row.prior_e4_source_sha256;prior_e4_reviewer_disposition=$row.prior_e4_reviewer_disposition;candidate_e703_review_status=$row.candidate_e703_review_status;match_basis=$hit.basis;matched_suite=$suite.suite_name;suite_tests=$suite.tests;suite_failures=$suite.failures;suite_errors=$suite.errors;suite_skipped=$suite.skipped;report_path=$suite.report_path;report_sha256=$suite.report_sha256;execution_scope='Candidate-e703 suite execution mapping only; no assertion-adequacy or owner/outcome closure'}) }
    if(!$matched.Count -and $path -cne 'app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt'){$links.Add([pscustomobject]@{usage_id=$id;candidate_source_path=$path;candidate_source_sha256=$row.candidate_e703_source_sha256;prior_e4_source_sha256=$row.prior_e4_source_sha256;prior_e4_reviewer_disposition=$row.prior_e4_reviewer_disposition;candidate_e703_review_status=$row.candidate_e703_review_status;match_basis='No exact recorded-evidence or test-source class match in the pinned full candidate capture';matched_suite='';suite_tests='';suite_failures='';suite_errors='';suite_skipped='';report_path='';report_sha256='';execution_scope='No suite-name match is not evidence of no indirect execution; review applicable evidence and test sources'})}
}
$uniqueUsage=@($links|Select-Object -ExpandProperty usage_id -Unique).Count;if($uniqueUsage -ne 17){throw "Changed/new usage coverage differs: $uniqueUsage of 17."}
$out=Join-Path $evidence 't121-e703-changed-usage-capture-map.csv';$links|Sort-Object usage_id,matched_suite|Export-Csv -LiteralPath $out -NoTypeInformation -Encoding utf8
$mapped=@($links|Where-Object{![string]::IsNullOrWhiteSpace($_.matched_suite)});$usageMapped=@($mapped|Select-Object -ExpandProperty usage_id -Unique).Count;$uniqueSuites=@($mapped|Select-Object -ExpandProperty matched_suite -Unique).Count;$cases=0;foreach($suiteName in @($mapped|Select-Object -ExpandProperty matched_suite -Unique)){$cases += [int](($mapped|Where-Object matched_suite -eq $suiteName|Select-Object -First 1).suite_tests)}
$result="PASS candidate-e4=e4c64e947bc9d06740c30068d764570d536a2a39 clean; candidate-e703=$revision clean; delta/new usage rows=$uniqueUsage; usage rows with candidate-run matches=$usageMapped; unique suites=$uniqueSuites; unique test cases=$cases; exact e4/e703 source and report pins verified; isolated direct-Logcat release probe included; unmatched rows remain explicitly listed. Execution mapping only; no semantic reviews closed."
$result|Set-Content -LiteralPath (Join-Path $evidence 't121-e703-changed-usage-capture-verification.txt') -Encoding utf8
$result
