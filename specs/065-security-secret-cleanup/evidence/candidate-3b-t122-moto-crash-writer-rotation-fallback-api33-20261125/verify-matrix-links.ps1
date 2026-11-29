[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
)

$ErrorActionPreference = 'Stop'
$matrixPath = Join-Path $RepositoryRoot 'specs/065-security-secret-cleanup/evidence/t122-independent-review-matrix-candidate-3b349c-20261124.md'
$matrixDirectory = Split-Path -Parent $matrixPath
$rows = @(
    Get-Content -LiteralPath $matrixPath |
        Where-Object { $_ -match '^\|\s*\d+\s*\|' }
)
if ($rows.Count -ne 56) {
    throw "Expected 56 numbered source rows; found $($rows.Count)."
}

$expected = 1
$linkCount = 0
$missing = [System.Collections.Generic.List[string]]::new()
foreach ($row in $rows) {
    $cells = @($row.Trim().Trim('|').Split('|') | ForEach-Object { $_.Trim() })
    if ($cells.Count -ne 7) {
        throw "Matrix row $expected has $($cells.Count) cells instead of seven."
    }
    if ([int]$cells[0] -ne $expected) {
        throw "Expected row $expected; found $($cells[0])."
    }
    if ($cells[4] -or $cells[5]) {
        throw "Reviewer disposition/rationale cells are not blank on row $expected."
    }
    foreach ($match in [regex]::Matches($cells[6], '\]\((?<target>[^)]+)\)')) {
        $target = $match.Groups['target'].Value
        if ($target -match '^[a-z]+://') {
            throw "Unexpected non-local evidence link on row ${expected}: $target"
        }
        $targetPath = ($target -split '#', 2)[0]
        $resolved = [IO.Path]::GetFullPath((Join-Path $matrixDirectory $targetPath))
        $linkCount++
        if (-not (Test-Path -LiteralPath $resolved -PathType Leaf)) {
            $missing.Add("row ${expected}: $target")
        }
    }
    $expected++
}
if ($missing.Count -gt 0) {
    $missing | ForEach-Object { [Console]::Error.WriteLine($_) }
    throw "Found $($missing.Count) missing matrix links."
}
"Candidate 3b349c903db7fa495133d29e71d9ebc802980ef0 / tree ea09d615a0386bf9ac4aef64b3356173d00e0774"
"Rows=$($rows.Count) EvidenceLinks=$linkCount MissingTargets=0 MalformedRows=0 ReviewerCellsBlank=True"
