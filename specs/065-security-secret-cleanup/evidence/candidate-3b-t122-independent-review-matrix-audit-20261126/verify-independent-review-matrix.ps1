[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
)

$ErrorActionPreference = 'Stop'
$matrixPath = Join-Path $RepositoryRoot 'specs/065-security-secret-cleanup/evidence/t122-independent-review-matrix-candidate-3b349c-20261124.md'
$matrixDirectory = Split-Path -Parent $matrixPath
$expectedCandidate = '3b349c903db7fa495133d29e71d9ebc802980ef0'
$expectedTree = 'ea09d615a0386bf9ac4aef64b3356173d00e0774'
$text = Get-Content -LiteralPath $matrixPath -Raw
if ($text -notmatch [regex]::Escape($expectedCandidate) -or $text -notmatch [regex]::Escape($expectedTree)) {
    throw 'The review matrix does not identify the expected candidate and tree.'
}

$rows = @(Get-Content -LiteralPath $matrixPath | Where-Object { $_ -match '^\|\s*\d+\s*\|' })
if ($rows.Count -ne 56) { throw "Expected 56 review rows; found $($rows.Count)." }

$allowed = @('Accept', 'Accept with limitation', 'Needs correction', 'Unable to conclude')
$counts = [ordered]@{ 'Accept' = 0; 'Accept with limitation' = 0; 'Needs correction' = 0; 'Unable to conclude' = 0 }
$missing = [System.Collections.Generic.List[string]]::new()
$expectedNumber = 1
foreach ($row in $rows) {
    $cells = @($row.Trim().Trim('|').Split('|') | ForEach-Object { $_.Trim() })
    if ($cells.Count -ne 7) { throw "Review row $expectedNumber has $($cells.Count) cells instead of seven." }
    if ([int]$cells[0] -ne $expectedNumber) { throw "Expected review row $expectedNumber; found $($cells[0])." }
    if ($cells[4] -notin $allowed) { throw "Review row $expectedNumber has invalid disposition '$($cells[4])'." }
    if ([string]::IsNullOrWhiteSpace($cells[5])) { throw "Review row $expectedNumber has no reviewer rationale." }
    $counts[$cells[4]]++
    foreach ($match in [regex]::Matches($cells[6], '\]\((?<target>[^)]+)\)')) {
        $target = $match.Groups['target'].Value
        if ($target -match '^[a-z]+://') { throw "Unexpected non-local link on row ${expectedNumber}: $target" }
        $targetPath = ($target -split '#', 2)[0]
        $resolved = [IO.Path]::GetFullPath((Join-Path $matrixDirectory $targetPath))
        if (-not (Test-Path -LiteralPath $resolved -PathType Leaf)) { $missing.Add("row ${expectedNumber}: $target") }
    }
    $expectedNumber++
}

if ($missing.Count -gt 0) {
    $missing | ForEach-Object { [Console]::Error.WriteLine($_) }
    throw "Found $($missing.Count) missing evidence links."
}

$linkCount = [regex]::Matches(($rows -join "`n"), '\]\([^)]+\)').Count
"Candidate=$expectedCandidate Tree=$expectedTree"
"Rows=$($rows.Count) EvidenceLinks=$linkCount MissingTargets=0"
"Dispositions: Accept=$($counts['Accept']); Accept with limitation=$($counts['Accept with limitation']); Needs correction=$($counts['Needs correction']); Unable to conclude=$($counts['Unable to conclude'])"
