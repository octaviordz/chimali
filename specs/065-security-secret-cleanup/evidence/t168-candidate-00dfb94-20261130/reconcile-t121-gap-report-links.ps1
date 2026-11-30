[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..\..')).Path,
    [string]$CandidateRevision = '00dfb94b8cbf41214b93302b99f5924e2cc34a38',
    [string]$CandidateTree = '1ff8840a2709104eae2eb42a68e91d25304881c3',
    [string]$PriorGapMap = (Join-Path $PSScriptRoot '..\candidate-e703-t121-inventory-refresh-20261128\t121-e703-historical-gap-test-execution-map.csv'),
    [string]$PriorInventory = (Join-Path $PSScriptRoot '..\candidate-e703-t121-inventory-refresh-20261128\source-inventory.json'),
    [string]$CandidateReportRoot = (Join-Path $PSScriptRoot '..\t161-full-host-regression-candidate-00dfb94-20261129')
)

$ErrorActionPreference = 'Stop'
$repo = [IO.Path]::GetFullPath($RepositoryRoot)
$revision = (& git -C $repo rev-parse HEAD).Trim()
$tree = (& git -C $repo rev-parse 'HEAD^{tree}').Trim()
if ($revision -cne $CandidateRevision -or $tree -cne $CandidateTree) {
    throw 'T168 report-link reconciliation requires the exact candidate revision and tree.'
}

function Get-GitBlobSha256 {
    param([string]$Repo, [string]$Revision, [string]$Path)
    $objectId = (& git -C $Repo rev-parse "$Revision`:$Path").Trim()
    if ($LASTEXITCODE -ne 0 -or $objectId -notmatch '^[0-9a-f]{40,64}$') {
        throw "Candidate blob is unavailable for $Path"
    }
    $start = [Diagnostics.ProcessStartInfo]::new()
    $start.FileName = (Get-Command git -ErrorAction Stop).Source
    $start.UseShellExecute = $false
    $start.RedirectStandardOutput = $true
    $start.RedirectStandardError = $true
    foreach ($argument in @('-C', $Repo, 'cat-file', 'blob', $objectId)) { [void]$start.ArgumentList.Add($argument) }
    $process = [Diagnostics.Process]::new()
    $process.StartInfo = $start
    [void]$process.Start()
    $content = [IO.MemoryStream]::new()
    $process.StandardOutput.BaseStream.CopyTo($content)
    $process.WaitForExit()
    if ($process.ExitCode -ne 0) { throw "Candidate blob read failed for ${Path}: $($process.StandardError.ReadToEnd())" }
    $digest = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($content.ToArray())).ToLowerInvariant()
    $content.Dispose()
    $process.Dispose()
    return $digest
}

$inventory = Get-Content -LiteralPath $PriorInventory -Raw | ConvertFrom-Json -Depth 100
if ($inventory.commit -cne 'e70363d947cf8245d59dd750fe6294daf93f0a21') { throw 'Prior T121 source inventory is not the reviewed e703 inventory.' }
$priorEvidenceRoot = Split-Path -Parent $PriorInventory
$priorManifestPath = Join-Path $priorEvidenceRoot 'SHA256SUMS.txt'
$priorManifest = @(Get-Content -LiteralPath $priorManifestPath)
foreach ($inputPath in @($PriorInventory, $PriorGapMap)) {
    $inputName = Split-Path -Leaf $inputPath
    $manifestRow = @($priorManifest | Where-Object { $_ -match ('^([0-9a-f]{64})  ' + [regex]::Escape($inputName) + '$') })
    if ($manifestRow.Count -ne 1) { throw "Prior evidence manifest does not uniquely pin $inputName." }
    [void]($manifestRow[0] -match '^([0-9a-f]{64})  ')
    $priorExpectedHash = $Matches[1]
    if ((Get-FileHash -LiteralPath $inputPath -Algorithm SHA256).Hash.ToLowerInvariant() -cne $priorExpectedHash) { throw "Prior evidence digest mismatch for $inputName." }
}
$gapRows = @(Import-Csv -LiteralPath $PriorGapMap | Where-Object { $_.independent_outcome_review -like 'Still pending*' })
if ($gapRows.Count -ne 347) { throw "Expected 347 open owner/outcome gaps; found $($gapRows.Count)." }
$usageById = @{}
foreach ($usage in $inventory.usages) { $usageById[[string]$usage.usage_id] = $usage }
$inventoryFileByPath = @{}
foreach ($file in $inventory.files) { $inventoryFileByPath[[string]$file.path] = $file }

$suiteByName = @{}
$reportIndex = [Collections.Generic.List[object]]::new()
$manifestPath = Join-Path $CandidateReportRoot 'SHA256SUMS.txt'
$manifestLines = @(Get-Content -LiteralPath $manifestPath)
foreach ($line in $manifestLines) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Candidate report bundle manifest has an invalid row.' }
    $expected = $Matches[1]
    $relativePath = $Matches[2] -replace '/', '\'
    $boundFile = Join-Path $CandidateReportRoot $relativePath
    if (-not (Test-Path -LiteralPath $boundFile -PathType Leaf) -or
        (Get-FileHash -LiteralPath $boundFile -Algorithm SHA256).Hash.ToLowerInvariant() -cne $expected) {
        throw "Candidate report bundle digest verification failed for $relativePath."
    }
}
$reportFiles = @(Get-ChildItem -LiteralPath $CandidateReportRoot -Recurse -File -Filter 'TEST-*.xml' | Sort-Object FullName)
foreach ($file in $reportFiles) {
    [xml]$document = Get-Content -LiteralPath $file.FullName -Raw
    $relative = $file.FullName.Substring([IO.Path]::GetFullPath($CandidateReportRoot).Length).TrimStart('\','/') -replace '\\','/'
    $digest = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    foreach ($suite in @($document.SelectNodes('//testsuite'))) {
        $name = [string]$suite.GetAttribute('name')
        if ([string]::IsNullOrWhiteSpace($name) -or $suiteByName.ContainsKey($name)) { throw "Missing or duplicate candidate suite name: $name" }
        $entry = [pscustomobject]@{
            suite_name = $name
            tests = [int]$suite.GetAttribute('tests')
            failures = [int]$suite.GetAttribute('failures')
            errors = [int]$suite.GetAttribute('errors')
            skipped = [int]$suite.GetAttribute('skipped')
            test_method_names = @($suite.SelectNodes('./testcase') | ForEach-Object { [string]$_.GetAttribute('name') } | Sort-Object -Unique)
            report_path = $relative
            report_sha256 = $digest
        }
        $suiteByName[$name] = $entry
        $reportIndex.Add($entry)
    }
}

$sourceFiles = @(& rg --files -g '*.kt' -g '*.java' (Join-Path $repo 'app') (Join-Path $repo 'core') (Join-Path $repo 'feature'))
if ($LASTEXITCODE -ne 0) { throw 'Candidate Kotlin/Java source enumeration failed.' }
$sourceCandidatesByName = @{}
foreach ($sourceFile in $sourceFiles) {
    $fullSourcePath = if ([IO.Path]::IsPathRooted($sourceFile)) { [IO.Path]::GetFullPath($sourceFile) } else { [IO.Path]::GetFullPath((Join-Path $repo $sourceFile)) }
    $relativeSourcePath = $fullSourcePath.Substring($repo.Length).TrimStart('\','/') -replace '\\','/'
    if ($relativeSourcePath -notmatch '(?i)(^|/)src/[^/]*test[^/]*/') { continue }
    $baseName = [IO.Path]::GetFileNameWithoutExtension($relativeSourcePath)
    if (-not $sourceCandidatesByName.ContainsKey($baseName)) { $sourceCandidatesByName[$baseName] = [Collections.Generic.List[string]]::new() }
    $sourceCandidatesByName[$baseName].Add($relativeSourcePath)
}
foreach ($suite in $suiteByName.Values) {
    $parts = [string]$suite.suite_name -split '\.'
    $simpleClassName = $parts[-1]
    $expectedPackage = if ($parts.Count -gt 1) { $parts[0..($parts.Count - 2)] -join '.' } else { '' }
    $suiteSourcePaths = [Collections.Generic.List[string]]::new()
    $suiteSourceHashes = [Collections.Generic.List[string]]::new()
    if ($sourceCandidatesByName.ContainsKey($simpleClassName)) {
        foreach ($candidatePath in $sourceCandidatesByName[$simpleClassName]) {
            $absolutePath = Join-Path $repo $candidatePath.Replace('/', [IO.Path]::DirectorySeparatorChar)
            $content = Get-Content -LiteralPath $absolutePath -Raw
            $packageMatch = [regex]::Match($content, '(?m)^\s*package\s+([A-Za-z0-9_.]+)')
            if ($packageMatch.Success -and $packageMatch.Groups[1].Value -ceq $expectedPackage) {
                $suiteSourcePaths.Add($candidatePath)
                $suiteSourceHashes.Add((Get-GitBlobSha256 -Repo $repo -Revision $CandidateRevision -Path $candidatePath))
            }
        }
    }
    $suite | Add-Member -NotePropertyName test_source_paths -NotePropertyValue @($suiteSourcePaths) -Force
    $suite | Add-Member -NotePropertyName test_source_sha256 -NotePropertyValue @($suiteSourceHashes) -Force
}
if ($reportFiles.Count -ne 198 -or $suiteByName.Count -ne 198) { throw "Expected 198 T161 reports/suites; found $($reportFiles.Count)/$($suiteByName.Count)." }
$testTotal = [int](($suiteByName.Values | Measure-Object -Property tests -Sum).Sum)
if ($testTotal -ne 1504) { throw "Expected 1,504 candidate tests; found $testTotal." }
foreach ($suite in $suiteByName.Values) {
    if ($suite.failures -ne 0 -or $suite.errors -ne 0 -or $suite.skipped -ne 0) { throw "Candidate suite was not all-pass: $($suite.suite_name)" }
}

$mapped = [Collections.Generic.List[object]]::new()
$sourceMismatches = [Collections.Generic.List[string]]::new()
foreach ($gap in $gapRows) {
    $id = [string]$gap.usage_id
    if (-not $usageById.ContainsKey($id)) { throw "The source inventory lacks historical usage $id." }
    $usage = $usageById[$id]
    $path = [string]$usage.inventory_file
    if ($path -cne [string]$gap.candidate_source_path -or -not $inventoryFileByPath.ContainsKey($path)) { throw "Inventory path differs for $id." }
    $inventoryFile = $inventoryFileByPath[$path]
    if ([string]$inventoryFile.sha256 -cne [string]$gap.candidate_source_sha256) { throw "Gap map and e703 inventory source hash differ for $id." }
    $sourceHash = Get-GitBlobSha256 -Repo $repo -Revision $CandidateRevision -Path $path
    if ($sourceHash -cne [string]$gap.candidate_source_sha256) { $sourceMismatches.Add($id) }

    $referenceMatches = [Collections.Generic.List[string]]::new()
    $matchingSuites = [Collections.Generic.List[object]]::new()
    $matchingTestMethods = [Collections.Generic.List[string]]::new()
    $matchingTestSourcePaths = [Collections.Generic.List[string]]::new()
    $matchingTestSourceHashes = [Collections.Generic.List[string]]::new()
    foreach ($suite in $suiteByName.Values) {
        $simpleName = ($suite.suite_name -split '\.')[-1]
        $tokenPattern = '(?i)(?<![A-Za-z0-9_])' + [regex]::Escape($simpleName) + '(?:Test|Tests)?(?![A-Za-z0-9_])'
        $references = @($usage.evidence_ids | ForEach-Object { [string]$_ } | Where-Object { $_ -match $tokenPattern })
        if ($references.Count -gt 0) {
            $matchingSuites.Add($suite)
            foreach ($methodName in $suite.test_method_names) {
                if (-not [string]::IsNullOrWhiteSpace($methodName)) {
                    $qualifiedMethod = "$($suite.suite_name)#$methodName"
                    if (-not $matchingTestMethods.Contains($qualifiedMethod)) { $matchingTestMethods.Add($qualifiedMethod) }
                }
            }
            foreach ($sourceIndex in 0..([Math]::Max(-1, $suite.test_source_paths.Count - 1))) {
                if ($suite.test_source_paths.Count -eq 0) { break }
                $sourcePath = [string]$suite.test_source_paths[$sourceIndex]
                $sourceDigest = [string]$suite.test_source_sha256[$sourceIndex]
                if (-not $matchingTestSourcePaths.Contains($sourcePath)) { $matchingTestSourcePaths.Add($sourcePath) }
                if (-not $matchingTestSourceHashes.Contains("$sourcePath=$sourceDigest")) { $matchingTestSourceHashes.Add("$sourcePath=$sourceDigest") }
            }
            foreach ($reference in $references) { if (-not $referenceMatches.Contains($reference)) { $referenceMatches.Add($reference) } }
        }
    }
    $mapped.Add([pscustomobject]@{
        usage_id = $id
        candidate_source_path = $path
        candidate_source_sha256 = $sourceHash
        source_hash_matches_gap_inventory = ($sourceHash -ceq [string]$gap.candidate_source_sha256)
        canonical_inventory_source_set = [string]$inventoryFile.source_set
        canonical_inventory_platform = [string]$inventoryFile.platform
        canonical_inventory_file_disposition = [string]$inventoryFile.disposition
        canonical_inventory_file_rationale = [string]$inventoryFile.rationale
        canonical_usage_symbol = [string]$usage.symbol
        canonical_classification_ids = (@($usage.classification_ids) -join '; ')
        canonical_boundary_ids = (@($usage.boundary_ids) -join '; ')
        canonical_requirement_ids = (@($usage.requirement_ids) -join '; ')
        canonical_categories = (@($usage.categories) -join '; ')
        canonical_application_owner = [string]$usage.application_owner
        canonical_borrowers = (@($usage.borrowers) -join '; ')
        canonical_ownership_transfer = [string]$usage.ownership_transfer
        canonical_acquisition_terminal_events = (@($usage.acquisition_terminal_events) -join '; ')
        canonical_persistence_restrictions = [string]$usage.persistence_restrictions
        canonical_logging_restrictions = [string]$usage.logging_restrictions
        canonical_evidence_ids = (@($usage.evidence_ids) -join '; ')
        canonical_usage_status = [string]$usage.status
        matching_suite_count = $matchingSuites.Count
        matching_suite_names = (@($matchingSuites | ForEach-Object { $_.suite_name } | Sort-Object -Unique) -join ' | ')
        matching_test_method_count = $matchingTestMethods.Count
        matching_test_method_names = ($matchingTestMethods -join ' | ')
        matching_test_source_paths = ($matchingTestSourcePaths -join ' | ')
        matching_test_source_path_sha256 = ($matchingTestSourceHashes -join ' | ')
        matching_report_paths = (@($matchingSuites | ForEach-Object { $_.report_path } | Sort-Object -Unique) -join ' | ')
        matching_report_sha256 = (@($matchingSuites | ForEach-Object { $_.report_sha256 } | Sort-Object -Unique) -join ' | ')
        evidence_id_name_tokens = ($referenceMatches -join ' | ')
        mapped_report_tests = [int](($matchingSuites | Select-Object -ExpandProperty tests | Measure-Object -Sum).Sum)
        reviewer_disposition = 'Pending; evidence-ID name match is not an assertion adequacy review'
    })
}
if ($sourceMismatches.Count -gt 0) { throw "Candidate source blob differs from gap inventory for $($sourceMismatches.Count) rows." }

$output = $PSScriptRoot
$mapped | Sort-Object usage_id | Export-Csv -LiteralPath (Join-Path $output 't168-candidate-00df-gap-report-crosswalk.csv') -NoTypeInformation -Encoding utf8
$reportIndex | Sort-Object suite_name | Select-Object suite_name,tests,failures,errors,skipped,@{Name='test_method_names';Expression={ @($_.test_method_names) -join '; ' }},@{Name='test_source_paths';Expression={ @($_.test_source_paths) -join '; ' }},@{Name='test_source_sha256';Expression={ @($_.test_source_sha256) -join '; ' }},report_path,report_sha256 | Export-Csv -LiteralPath (Join-Path $output 't168-candidate-00df-report-index.csv') -NoTypeInformation -Encoding utf8
$usageCount = @($mapped | Where-Object matching_suite_count -gt 0 | Select-Object -ExpandProperty usage_id -Unique).Count
$linkCount = [int](($mapped | Measure-Object -Property matching_suite_count -Sum).Sum)
$uniqueSuiteNames = @($mapped | ForEach-Object { if ($_.matching_suite_names) { $_.matching_suite_names -split ' \| ' } } | Sort-Object -Unique)
$uniqueTests = 0
foreach ($suiteName in $uniqueSuiteNames) { $uniqueTests += [int]$suiteByName[$suiteName].tests }
$sourceSetCounts = [ordered]@{}
foreach ($group in @($gapRows | Group-Object -Property inventory_source_set | Sort-Object Name)) { $sourceSetCounts[[string]$group.Name] = $group.Count }
[pscustomobject]@{
    candidate_commit = $CandidateRevision
    candidate_tree = $CandidateTree
    gap_rows = $gapRows.Count
    candidate_source_hash_matches = $gapRows.Count - $sourceMismatches.Count
    historical_test_source_rows = @($gapRows | Where-Object { $_.source_kind -eq 'test-source' }).Count
    historical_non_test_source_rows = @($gapRows | Where-Object { $_.source_kind -eq 'non-test source' }).Count
    historical_source_set_counts = $sourceSetCounts
    report_files = $reportFiles.Count
    report_suites = $suiteByName.Count
    passed_tests = $testTotal
    report_bundle_manifest_sha256 = (Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
    verified_report_bundle_manifest_entries = $manifestLines.Count
    mapped_usage_rows = $usageCount
    usage_suite_links = $linkCount
    unique_suites = $uniqueSuiteNames.Count
    linked_suites_with_candidate_test_source = @($uniqueSuiteNames | Where-Object { @($suiteByName[$_].test_source_paths).Count -gt 0 }).Count
    unique_candidate_test_source_files = @($mapped | ForEach-Object { if ($_.matching_test_source_paths) { $_.matching_test_source_paths -split ' \| ' } } | Sort-Object -Unique).Count
    unique_reported_test_cases = $uniqueTests
    disposition = 'Cross-reference only; every historical owner/outcome review remains pending'
} | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $output 't168-candidate-00df-report-crosswalk-summary.json') -Encoding utf8
