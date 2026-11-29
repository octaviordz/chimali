[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$EvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$CandidateRoot,
    [Parameter(Mandatory=$true)][string]$CandidateEvidenceDirectory,
    [Parameter(Mandatory=$true)][string]$SourceEquivalenceCsv,
    [Parameter(Mandatory=$true)][string]$UnmappedWorklistCsv,
    [Parameter(Mandatory=$true)][string]$BundleRoot
)

$ErrorActionPreference = 'Stop'
$evidence = [IO.Path]::GetFullPath($EvidenceDirectory)
$candidate = [IO.Path]::GetFullPath($CandidateRoot)
$candidateEvidence = [IO.Path]::GetFullPath($CandidateEvidenceDirectory)
$bundle = [IO.Path]::GetFullPath($BundleRoot)
$revision = 'e70363d947cf8245d59dd750fe6294daf93f0a21'
$tree = 'b747e9416aa3f8e4b15e1e7a47862649e86e01f6'

if ((& git -C $candidate rev-parse HEAD).Trim() -cne $revision -or
    (& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $tree -or
    @(& git -C $candidate status --porcelain).Count -ne 0) {
    throw 'Frozen candidate e703 identity/cleanliness mismatch.'
}

$inventory = Get-Content -LiteralPath (Join-Path $candidateEvidence 'source-inventory.json') -Raw | ConvertFrom-Json -Depth 100
if ($inventory.commit -cne $revision -or $inventory.tree -cne $tree) { throw 'Inventory candidate binding mismatch.' }
$files = @{}
foreach ($file in $inventory.files) { $files[[string]$file.path] = $file }
$suiteRows = @(Import-Csv -LiteralPath (Join-Path $candidateEvidence 't121-e703-candidate-run-test-suite-report-index.csv'))
$suiteMap = @{}
foreach ($suite in $suiteRows) { $suiteMap[[string]$suite.suite_name] = $suite }
$equivalence = @{}
foreach ($row in Import-Csv -LiteralPath $SourceEquivalenceCsv) { $equivalence[[string]$row.Path] = $row }
$worklist = @(Import-Csv -LiteralPath $UnmappedWorklistCsv)
$results = [Collections.Generic.List[object]]::new()
$suffixes = @('Test', 'Tests', 'PrivacyTest', 'DeviceTest', 'AndroidTest', 'IntegrationTest')

foreach ($row in $worklist) {
    $sourcePath = [string]$row.source_path
    $sourcePresent = $files.ContainsKey($sourcePath)
    $sourceHash = if ($sourcePresent) { [string]$files[$sourcePath].sha256 } else { '' }
    if ($sourcePresent -and (!$sourceHash -or $sourceHash -cne [string]$row.current_candidate_source_sha256)) {
        throw "Current source inventory pin mismatch: $sourcePath"
    }
    if (!$equivalence.ContainsKey($sourcePath) -or $equivalence[$sourcePath].Equivalent -cne 'True') {
        throw "T122 source equivalence missing or false: $sourcePath"
    }

    $testMatches = [Collections.Generic.List[object]]::new()
    if ($sourcePresent) {
        $parts = $sourcePath -split '/'
        $srcIndex = [Array]::IndexOf($parts, 'src')
        if ($srcIndex -lt 0 -or $srcIndex -lt 1) { throw "Cannot derive source module: $sourcePath" }
        $module = ($parts[0..($srcIndex - 1)] -join '/')
        $languageIndex = [Array]::FindIndex($parts, [Math]::Max(0, $srcIndex + 1), [Predicate[string]]{ param($part) $part -in @('java','kotlin') })
        if ($languageIndex -lt 0) { throw "Cannot derive source package: $sourcePath" }
        $packagePath = if ($languageIndex + 1 -lt $parts.Length - 1) { $parts[($languageIndex + 1)..($parts.Length - 2)] -join '/' } else { '' }
        $baseName = [IO.Path]::GetFileNameWithoutExtension($sourcePath)
        $productionText = Get-Content -LiteralPath (Join-Path $candidate $sourcePath.Replace('/', [IO.Path]::DirectorySeparatorChar)) -Raw
        if ($productionText -notmatch ('(?m)\b(?:class|interface|object|typealias|fun)\s+' + [regex]::Escape($baseName) + '\b')) {
            throw "Production declaration does not match source basename: $sourcePath"
        }
        $packageMatch = [regex]::Match($productionText, '(?m)^\s*package\s+([A-Za-z0-9_.]+)\s*$')
        if (!$packageMatch.Success) { throw "Production package declaration absent: $sourcePath" }
        $productionFqcn = $packageMatch.Groups[1].Value + '.' + $baseName

        foreach ($testFile in $inventory.files) {
            $testPath = [string]$testFile.path
            if ($testPath -notmatch '(^|/)src/[^/]*(test|Test)[^/]*/') { continue }
            $testParts = $testPath -split '/'
            $testSrcIndex = [Array]::IndexOf($testParts, 'src')
            if ($testSrcIndex -lt 1 -or ($testParts[0..($testSrcIndex - 1)] -join '/') -cne $module) { continue }
            $testLanguageIndex = [Array]::FindIndex($testParts, [Math]::Max(0, $testSrcIndex + 1), [Predicate[string]]{ param($part) $part -in @('java','kotlin') })
            if ($testLanguageIndex -lt 0) { continue }
            $testPackagePath = if ($testLanguageIndex + 1 -lt $testParts.Length - 1) { $testParts[($testLanguageIndex + 1)..($testParts.Length - 2)] -join '/' } else { '' }
            $testBase = [IO.Path]::GetFileNameWithoutExtension($testPath)
            $testSource = Join-Path $candidate $testPath.Replace('/', [IO.Path]::DirectorySeparatorChar)
            if (!(Test-Path -LiteralPath $testSource) -or (Get-FileHash $testSource -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$testFile.sha256) {
                throw "Candidate test-source hash mismatch: $testPath"
            }
            $fileNameMatch = $testBase -cin @($suffixes | ForEach-Object { $baseName + $_ })
            $escapedBase = [regex]::Escape($baseName)
            $testText = Get-Content -LiteralPath $testSource -Raw
            $samePackage = $testPackagePath -ceq $packagePath
            $sourceReferenceMatch = $samePackage -and ($testText -match ('(?<![A-Za-z0-9_])' + $escapedBase + '(?![A-Za-z0-9_])'))
            $importReferenceMatch = $testText -match ('(?m)^\s*import\s+' + [regex]::Escape($productionFqcn) + '(?:\s+as\s+[A-Za-z0-9_]+)?\s*$')
            if (!(($samePackage -and $fileNameMatch) -or $sourceReferenceMatch -or $importReferenceMatch)) { continue }
            if ($samePackage -and $fileNameMatch) {
                $basis = 'Exact same-module/package production basename plus test suffix'
            } elseif ($sourceReferenceMatch) {
                $basis = 'Exact production source basename referenced in same-module/package test source'
            } else {
                $basis = 'Exact production fully-qualified type imported by same-module test source'
            }
            $matchedSuites = @($suiteMap.Keys | Where-Object {
                $simple = ($_ -split '\.')[-1]
                $simple -ceq $testBase -or $simple.StartsWith($testBase + '$', [StringComparison]::Ordinal)
            })
            foreach ($suiteName in $matchedSuites) {
                $suite = $suiteMap[$suiteName]
                if ([int]$suite.failures -ne 0 -or [int]$suite.errors -ne 0 -or [int]$suite.skipped -ne 0) {
                    throw "Mapped suite is not all-pass: $suiteName"
                }
                $reportPath = Join-Path $bundle ([string]$suite.report_path).Replace('/', [IO.Path]::DirectorySeparatorChar)
                if (!(Test-Path -LiteralPath $reportPath) -or (Get-FileHash $reportPath -Algorithm SHA256).Hash.ToLowerInvariant() -cne [string]$suite.report_sha256) {
                    throw "Mapped report absent or hash mismatch: $suiteName"
                }
                $testMatches.Add([pscustomobject]@{ test_path=$testPath; test_sha256=$testFile.sha256; suite=$suite; test_base=$testBase; basis=$basis })
            }
        }
    }

    foreach ($match in $testMatches) {
        $results.Add([pscustomobject]@{
            t122_matrix_row=$row.t122_matrix_row
            production_source_path=$sourcePath
            production_source_sha256=$sourceHash
            source_equivalent_to_reviewed_candidate=$row.source_equivalent_to_reviewed_candidate
            active_candidate_usage_ids=$row.active_candidate_usage_ids
            candidate_test_source_path=$match.test_path
            candidate_test_source_sha256=$match.test_sha256
            matched_suite=$match.suite.suite_name
            tests=$match.suite.tests
            failures=$match.suite.failures
            errors=$match.suite.errors
            skipped=$match.suite.skipped
            report_path=$match.suite.report_path
            report_sha256=$match.suite.report_sha256
            match_basis=$match.basis + ' + exact JUnit suite simple name/nested suite prefix'
            scope_limit='Execution cross-reference only; inspect test assertions separately; does not close emitter, destination, failure-path, or terminal-outcome coverage.'
        })
    }
}

$outputPath = Join-Path $evidence 't122-e703-source-name-test-crosswalk.csv'
$results | Sort-Object { [int]$_.t122_matrix_row } | Export-Csv -LiteralPath $outputPath -NoTypeInformation -Encoding utf8
$uniqueSuites = @($results | Select-Object -ExpandProperty matched_suite -Unique).Count
$uniqueTests = 0
foreach ($suiteName in @($results | Select-Object -ExpandProperty matched_suite -Unique)) {
    $uniqueTests += [int](($results | Where-Object matched_suite -eq $suiteName | Select-Object -First 1).tests)
}
$summary = "PASS candidate=$revision/$tree; T122 unmatched rows=$($worklist.Count); source/test/report links=$($results.Count) via verified same-module source-name/token/import associations; unique suites=$uniqueSuites; unique passing tests=$uniqueTests; report hashes and candidate source/test hashes verified. Execution cross-reference only; no T122 semantic dispositions closed."
$summary | Set-Content -LiteralPath (Join-Path $evidence 't122-e703-source-name-test-crosswalk-verification.txt') -Encoding utf8
$summary
