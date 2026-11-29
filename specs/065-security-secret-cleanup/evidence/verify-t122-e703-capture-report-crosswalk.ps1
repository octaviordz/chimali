[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$EvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$CandidateRoot,
    [Parameter(Mandatory=$true)][string]$CandidateEvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$SourceEquivalenceCsv,
    [Parameter(Mandatory=$true)][string]$ReviewMatrix,
    [Parameter(Mandatory=$true)][string]$BundleRoot
)
$ErrorActionPreference='Stop'
$evidence=[IO.Path]::GetFullPath($EvidenceDirectory);$candidate=[IO.Path]::GetFullPath($CandidateRoot);$candidateEvidence=[IO.Path]::GetFullPath($CandidateEvidenceDirectory);$bundle=[IO.Path]::GetFullPath($BundleRoot)
if((& git -C $candidate rev-parse HEAD).Trim() -cne 'e70363d947cf8245d59dd750fe6294daf93f0a21' -or (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne 'b747e9416aa3f8e4b15e1e7a47862649e86e01f6' -or @(& git -C $candidate status --porcelain).Count -ne 0){throw 'Frozen e703 candidate identity/cleanliness mismatch.'}
$inventory=Get-Content -LiteralPath (Join-Path $candidateEvidence 'source-inventory.json') -Raw|ConvertFrom-Json -Depth 100
if($inventory.commit -cne 'e70363d947cf8245d59dd750fe6294daf93f0a21' -or $inventory.tree -cne 'b747e9416aa3f8e4b15e1e7a47862649e86e01f6'){throw 'T121 inventory is not bound to candidate e703.'}
$equivalence=@(Import-Csv -LiteralPath $SourceEquivalenceCsv)
if($equivalence.Count -ne 56 -or @($equivalence|Where-Object{$_.Equivalent -cne 'True' -or $_.ReviewedPresent -cne $_.CurrentPresent -or $_.ReviewedCandidateBlob -cne $_.CurrentCandidateBlob}).Count){throw 'The 56-row T122 source-equivalence result is incomplete or reports a difference.'}
$matrixRows=[Collections.Generic.List[object]]::new();$pathSet=[Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal);$rowByUsage=@{}
foreach($line in Get-Content -LiteralPath $ReviewMatrix){
    if($line -notmatch '^\|\s*(?<row>\d+)\s*\|'){continue}
    $cells=$line.Split('|');$number=[int]$cells[1].Trim();$path=$cells[2].Trim() -replace '^Removed from candidate:\s*','';$path=$path.Trim().Trim('`');$usageCell=$cells[3]
    if(!$pathSet.Add($path)){throw "Duplicate T122 matrix path: $path"}
    $ids=@([regex]::Matches($usageCell,'U-[A-Z0-9-]+')|ForEach-Object{$_.Value}|Select-Object -Unique)
    foreach($id in $ids){if(!$rowByUsage.ContainsKey($id)){$rowByUsage[$id]=[Collections.Generic.List[int]]::new()};$rowByUsage[$id].Add($number)}
    $matrixRows.Add([pscustomobject]@{number=$number;path=$path;usage_ids=$ids;classification_id=$cells[4].Trim();reviewed_disposition=$cells[5].Trim();reviewed_scope_note=$cells[6].Trim();review_evidence=$cells[7].Trim()})
}
if($matrixRows.Count -ne 56 -or $rowByUsage.Count -ne 72){throw "Expected 56 matrix rows / 72 usage references, got $($matrixRows.Count) / $($rowByUsage.Count)."}
$equivPaths=[Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal);foreach($r in $equivalence){[void]$equivPaths.Add([string]$r.Path)}
if(@($pathSet|Where-Object{-not $equivPaths.Contains($_)}).Count -or @($equivPaths|Where-Object{-not $pathSet.Contains($_)}).Count){throw 'T122 source-equivalence paths differ from the reviewed matrix.'}
$usageMap=@{};foreach($u in $inventory.usages){$usageMap[[string]$u.usage_id]=$u}
$fileMap=@{};foreach($file in $inventory.files){$fileMap[[string]$file.path]=$file}
foreach($equivRow in $equivalence){
    $currentFile=Join-Path $candidate ([string]$equivRow.Path).Replace('/',[IO.Path]::DirectorySeparatorChar)
    if([string]$equivRow.CurrentPresent -ceq 'True'){
        if(!$fileMap.ContainsKey([string]$equivRow.Path) -or !(Test-Path -LiteralPath $currentFile -PathType Leaf) -or (Get-FileHash -LiteralPath $currentFile -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$fileMap[[string]$equivRow.Path].sha256){throw "Current e703 source hash mismatch: $($equivRow.Path)"}
    }elseif($fileMap.ContainsKey([string]$equivRow.Path) -or (Test-Path -LiteralPath $currentFile)){throw "Removed e703 source unexpectedly exists: $($equivRow.Path)"}
}
$candidateIds=@{};foreach($id in $rowByUsage.Keys){if($usageMap.ContainsKey($id)){$candidateIds[$id]=$true}}
$retired=@($rowByUsage.Keys|Where-Object{-not $usageMap.ContainsKey($_)})
if($retired.Count -ne 1 -or $retired[0] -cne 'U-BT-HID-AUTH-IMPL-OWNER-001'){throw "Unexpected absent T122 matrix usage IDs: $($retired -join ', ')"}
$t121Links=@(Import-Csv -LiteralPath (Join-Path $candidateEvidence 't121-e703-historical-gap-evidence-id-report-links.csv'))
$suiteIndex=@{};foreach($s in Import-Csv -LiteralPath (Join-Path $candidateEvidence 't121-e703-candidate-run-test-suite-report-index.csv')){$suiteIndex[[string]$s.suite_name]=$s}
$linked=[Collections.Generic.List[object]]::new()
foreach($link in $t121Links){
    $id=[string]$link.usage_id;if(!$rowByUsage.ContainsKey($id)){continue}
    $suite=[string]$link.matched_suite;if(!$suiteIndex.ContainsKey($suite)){throw "T121 mapped suite missing: $suite"};$report=$suiteIndex[$suite]
    if([string]$report.report_sha256 -cne [string]$link.report_sha256 -or [int]$report.tests -ne [int]$link.suite_tests){throw "T121 capture report differs for $id / $suite"}
    $fullReport=Join-Path $bundle ([string]$report.report_path).Replace('/',[IO.Path]::DirectorySeparatorChar)
    if(!(Test-Path -LiteralPath $fullReport) -or (Get-FileHash -LiteralPath $fullReport -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$report.report_sha256){throw "Candidate capture report missing or digest mismatch: $($report.report_path)"}
    $linked.Add([pscustomobject]@{t122_matrix_row_numbers=((@($rowByUsage[$id]|Sort-Object -Unique)) -join ';');usage_id=$id;candidate_source_path=$link.candidate_source_path;candidate_source_sha256=$link.candidate_source_sha256;evidence_id_reference=$link.evidence_id_reference;matched_suite=$suite;suite_tests=$report.tests;failures=$report.failures;errors=$report.errors;skipped=$report.skipped;report_path=$report.report_path;report_sha256=$report.report_sha256;result_scope='Candidate-e703 suite execution cross-reference only; no T122 reviewer disposition or destination/privacy outcome is established'})
}
$mappedUsages=@($linked|Select-Object -ExpandProperty usage_id -Unique).Count;$mappedSuites=@($linked|Select-Object -ExpandProperty matched_suite -Unique).Count;$uniqueCases=0
foreach($name in @($linked|Select-Object -ExpandProperty matched_suite -Unique)){$uniqueCases += [int]$suiteIndex[$name].tests}
$coveredMatrixRows=[Collections.Generic.HashSet[int]]::new();foreach($entry in $linked){foreach($number in $entry.t122_matrix_row_numbers -split ';'){[void]$coveredMatrixRows.Add([int]$number)}}
if($mappedUsages -ne 39 -or $linked.Count -ne 47 -or $mappedSuites -ne 37 -or $uniqueCases -ne 485 -or $coveredMatrixRows.Count -ne 34){throw "T122 mapping totals differ: link rows=$($linked.Count), usages=$mappedUsages, matrix rows=$($coveredMatrixRows.Count), suites=$mappedSuites, cases=$uniqueCases."}
$unlinkedMatrixRows=@($matrixRows|Where-Object{-not $coveredMatrixRows.Contains([int]$_.number)}|ForEach-Object{[int]$_.number}|Sort-Object)
if($unlinkedMatrixRows.Count -ne 22){throw "Expected 22 matrix rows without report-name links; found $($unlinkedMatrixRows.Count)."}
$unmapped=[Collections.Generic.List[object]]::new();$citedEvidenceFileCount=0;$presentEvidenceFileCount=0;$missingEvidenceFiles=[Collections.Generic.List[string]]::new()
foreach($row in $matrixRows|Where-Object{[int]$_.number -in $unlinkedMatrixRows}){
    $activeIds=@($row.usage_ids|Where-Object{$usageMap.ContainsKey($_)})
    $allEvidence=[Collections.Generic.List[string]]::new()
    foreach($id in $activeIds){foreach($ref in @($usageMap[$id].evidence_ids|ForEach-Object{[string]$_})){if($ref -and $ref -notin $allEvidence){$allEvidence.Add($ref)}}}
    $evidenceLinks=@([regex]::Matches([string]$row.review_evidence,'\]\((?<href>[^)]+)\)')|ForEach-Object{$_.Groups['href'].Value})
    $rowMissingEvidence=[Collections.Generic.List[string]]::new();foreach($ref in $evidenceLinks){$citedEvidenceFileCount++;$refPath=Join-Path $evidence $ref;if(Test-Path -LiteralPath $refPath -PathType Leaf){$presentEvidenceFileCount++}else{$rowMissingEvidence.Add($ref);$missingEvidenceFiles.Add("row $($row.number): $ref")}}
    $sourceHash='absent';if($fileMap.ContainsKey([string]$row.path)){$sourceHash=[string]$fileMap[[string]$row.path].sha256}
    $equivalent=$equivalence|Where-Object Path -ceq $row.path|Select-Object -First 1
    $state='Active source; no exact suite-name token in its usage evidence IDs matched the candidate-e703 run report index.'
    $action='Independently assess the cited row-specific artifacts and source/build/test identity. The exact suite-name report map is absent, but the cited evidence documents remain. Use the source equivalence and evidence identity to decide carry-forward; request a focused candidate-e703 observation only for outcomes the existing artifacts do not establish. Do not infer untested behavior from a name-match absence.'
    if(!$activeIds.Count){$state='Retired source; no active candidate usage in e703.';$action='Retain and confirm the reviewed removal disposition; do not schedule an implementation probe unless the source returns to scope.'}
    $unmapped.Add([pscustomobject]@{t122_matrix_row=$row.number;source_path=$row.path;source_equivalent_to_reviewed_candidate=$equivalent.Equivalent;current_candidate_source_sha256=$sourceHash;matrix_classification_id=$row.classification_id;reviewed_disposition=$row.reviewed_disposition;candidate_usage_ids=($row.usage_ids -join ';');active_candidate_usage_ids=($activeIds -join ';');recorded_evidence_ids=($allEvidence -join ' | ');reviewed_scope_note=$row.reviewed_scope_note;review_evidence_reference=$row.review_evidence;cited_evidence_file_count=$evidenceLinks.Count;present_evidence_file_count=($evidenceLinks.Count-$rowMissingEvidence.Count);missing_evidence_files=($rowMissingEvidence -join ';');capture_report_link_state=$state;follow_up=$action})
}
if($unmapped.Count -ne 22 -or @($unmapped|Where-Object{$_.t122_matrix_row -eq 56 -and $_.active_candidate_usage_ids}).Count -or @($unmapped|Where-Object{$_.t122_matrix_row -ne 56 -and !$_.active_candidate_usage_ids}).Count -or $citedEvidenceFileCount -ne 89 -or $presentEvidenceFileCount -ne 89 -or $missingEvidenceFiles.Count){throw "Unmapped matrix follow-up rows/evidence references do not reconcile: rows=$($unmapped.Count); cited=$citedEvidenceFileCount; present=$presentEvidenceFileCount; missing=$($missingEvidenceFiles.Count). $($missingEvidenceFiles -join '; ')"}
$outPath=Join-Path $evidence 't122-e703-full-capture-report-crosswalk.csv'
$summaryPath=Join-Path $evidence 't122-e703-full-capture-report-crosswalk-verification.txt'
$unmappedPath=Join-Path $evidence 't122-e703-unmapped-report-link-worklist.csv'
$linked|Sort-Object t122_matrix_row_numbers,usage_id,matched_suite|Export-Csv -LiteralPath $outPath -NoTypeInformation -Encoding utf8
$unmapped|Sort-Object {[int]$_.t122_matrix_row}|Export-Csv -LiteralPath $unmappedPath -NoTypeInformation -Encoding utf8
$result="PASS candidate=e70363d947cf8245d59dd750fe6294daf93f0a21; T122 source rows=56 exact and equivalent to reviewed blobs; matrix usage IDs=72; active candidate usages=71; retired HID usage absent=1; report links cover 34 of 56 matrix rows and 39 active usages via 37 suites / 485 unique passing tests; 22 matrix rows without name/report links=$($unlinkedMatrixRows -join ','); those rows cite 89/89 existing evidence files; row/suite links=$($linked.Count); unmapped follow-up CSV=$($unmappedPath); report digests verified. Name-match absence does not imply evidence absence; this is execution cross-reference only, T122 remains open."
$result|Set-Content -LiteralPath $summaryPath -Encoding utf8
$result
