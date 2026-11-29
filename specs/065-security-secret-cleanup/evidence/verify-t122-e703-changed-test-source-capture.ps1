[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$CandidateE4Root,
    [Parameter(Mandatory=$true)][string]$CandidateE703Root,
    [Parameter(Mandatory=$true)][string]$CandidateEvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$EvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$BundleRoot,
    [Parameter(Mandatory=$true)][string]$DirectLogcatEvidenceDirectory
)
$ErrorActionPreference='Stop'
$e4=[IO.Path]::GetFullPath($CandidateE4Root);$e703=[IO.Path]::GetFullPath($CandidateE703Root);$candidateEvidence=[IO.Path]::GetFullPath($CandidateEvidenceDirectory);$evidence=[IO.Path]::GetFullPath($EvidenceDirectory);$bundle=[IO.Path]::GetFullPath($BundleRoot);$direct=[IO.Path]::GetFullPath($DirectLogcatEvidenceDirectory)
$e4Revision='e4c64e947bc9d06740c30068d764570d536a2a39';$e703Revision='e70363d947cf8245d59dd750fe6294daf93f0a21';$e703Tree='b747e9416aa3f8e4b15e1e7a47862649e86e01f6'
if((& git -C $e4 rev-parse HEAD).Trim() -cne $e4Revision -or @(& git -C $e4 status --porcelain).Count -ne 0){throw 'Candidate e4 checkout is not the expected clean reviewed commit.'}
if((& git -C $e703 rev-parse HEAD).Trim() -cne $e703Revision -or (& git -C $e703 rev-parse 'HEAD^{tree}').Trim() -cne $e703Tree -or @(& git -C $e703 status --porcelain).Count -ne 0){throw 'Candidate e703 checkout is not the expected clean commit/tree.'}
$reportIndex=@{};foreach($r in Import-Csv -LiteralPath (Join-Path $candidateEvidence 't121-e703-candidate-run-test-suite-report-index.csv')){$reportIndex[[string]$r.suite_name]=$r}
$paths=@(
    [pscustomobject]@{path='app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt';suite='com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest';matrix_rows='10;12';capture='Feature 058 candidate-e703 full capture'},
    [pscustomobject]@{path='feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt';suite='com.chimali.fido2.service.Fido2AuthNotificationPrivacyDeviceTest';matrix_rows='13';capture='Feature 058 candidate-e703 full capture'},
    [pscustomobject]@{path='app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt';suite='com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest';matrix_rows='8';capture='Exact candidate-e703 diagnosticDebug repeat'},
    [pscustomobject]@{path='app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt';suite='com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest';matrix_rows='8';capture='Exact candidate-e703 diagnosticRelease repeat'}
)
$directPins=Get-Content -LiteralPath (Join-Path $direct 'source-hashes.json') -Raw|ConvertFrom-Json
$directReport=@{}
foreach($variant in @('debug','release')){
    $log=Get-Content -LiteralPath (Join-Path $direct "diagnostic$variant-instrumentation.txt") -Raw
    if($log -notmatch 'OK \(1 test\)'){throw "Direct Logcat $variant probe is not 1/1 passing."}
    $directReport[$variant]=$log
}
$rows=[Collections.Generic.List[object]]::new()
foreach($entry in $paths){
    $l4=@(& git -C $e4 ls-tree $e4Revision -- $entry.path);$l703=@(& git -C $e703 ls-tree $e703Revision -- $entry.path)
    $blob4='absent';$blob703='absent';if($l4.Count){$blob4=($l4[0] -split '\s+')[2]};if($l703.Count){$blob703=($l703[0] -split '\s+')[2]}
    if($blob703 -eq 'absent'){throw "Candidate e703 test source is missing: $($entry.path)"}
    $file=Join-Path $e703 $entry.path.Replace('/',[IO.Path]::DirectorySeparatorChar);$sha=(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
    if($entry.capture -like 'Feature 058*'){
        if(!$reportIndex.ContainsKey($entry.suite)){throw "Required current capture suite is missing: $($entry.suite)"};$report=$reportIndex[$entry.suite]
        $reportPath=Join-Path $bundle ([string]$report.report_path).Replace('/',[IO.Path]::DirectorySeparatorChar)
        if(!(Test-Path -LiteralPath $reportPath) -or (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$report.report_sha256){throw "Candidate run report missing/hash mismatch: $($entry.suite)"}
        if([int]$report.tests -ne 2 -or [int]$report.failures -ne 0 -or [int]$report.errors -ne 0 -or [int]$report.skipped -ne 0){throw "Candidate run suite result is not 2/2 passing: $($entry.suite)"}
        $tests=[string]$report.tests;$failures=[string]$report.failures;$errors=[string]$report.errors;$skipped=[string]$report.skipped;$reportPathRelative=[string]$report.report_path;$reportSha=[string]$report.report_sha256
    }else{
        $pin=$directPins|Where-Object{$_.path -ceq $entry.path}|Select-Object -First 1
        if(!$pin -or [string]$pin.sha256 -cne $sha){throw "Direct Logcat test source hash is not pinned: $($entry.path)"}
        if($entry.capture -like '*Debug*'){$variant='debug'}else{$variant='release'}
        $tests='1';$failures='0';$errors='0';$skipped='0';$reportPathRelative="candidate-e703-t122-direct-logcat-api35-20261128/diagnostic${variant}-instrumentation.txt";$reportSha=(Get-FileHash -LiteralPath (Join-Path $direct "diagnostic$variant-instrumentation.txt") -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    $rows.Add([pscustomobject]@{candidate_revision=$e703Revision;t122_matrix_rows=$entry.matrix_rows;test_source_path=$entry.path;test_source_git_blob_e4=$blob4;test_source_git_blob_e703=$blob703;test_source_changed_since_e4=($blob4 -cne $blob703);test_source_sha256_e703=$sha;candidate_capture=$entry.capture;matched_suite=$entry.suite;tests=$tests;failures=$failures;errors=$errors;skipped=$skipped;report_path=$reportPathRelative;report_sha256=$reportSha;interpretation='Test execution is candidate-e703 bound; this mapping alone does not establish all assertions needed by the associated T122 source row or production-signed/OEM behavior.'})
}
if($rows.Count -ne 4 -or @($rows|Where-Object{[int]$_.failures -ne 0 -or [int]$_.errors -ne 0 -or [int]$_.skipped -ne 0}).Count){throw 'Changed-test-source candidate capture results do not reconcile.'}
$out=Join-Path $evidence 't122-e703-changed-test-source-capture-map.csv';$rows|Export-Csv -LiteralPath $out -NoTypeInformation -Encoding utf8
$result="PASS e4=$e4Revision; e703=$e703Revision/$e703Tree clean; changed test sources: configured writer=$(($rows|Where-Object test_source_path -like '*ConfiguredFidoDiagnosticPrivacyTest.kt').Count), notification=$(($rows|Where-Object test_source_path -like '*Fido2AuthNotificationPrivacyDeviceTest.kt').Count), direct Logcat debug/release pinned; full-capture suites=2+2 tests passing; direct probes=1+1 passing; reports/source blobs verified. Candidate-e703 independent review is complete with limitations; assertion-level T122 emitter/destination/failure coverage remains open."
$result|Set-Content -LiteralPath (Join-Path $evidence 't122-e703-changed-test-source-capture-verification.txt') -Encoding utf8
$result
