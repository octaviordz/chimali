param(
    [string]$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
)

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path $RepositoryRoot).Path
$evidence = Join-Path $root 'specs/065-security-secret-cleanup/evidence'
$censusPath = Join-Path $evidence 'diagnostic-source-census-candidate-3b349c-20261123.md'
$dispositionsPath = Join-Path $evidence 'diagnostic-emitter-dispositions-candidate-3b349c-20261123.md'
$assessmentPath = Join-Path $root 'specs/065-security-secret-cleanup/assessment.md'
$inventoryPath = Join-Path $root 'specs/065-security-secret-cleanup/source-inventory.json'
$expectedCommit = '3b349c903db7fa495133d29e71d9ebc802980ef0'
$expectedTree = 'ea09d615a0386bf9ac4aef64b3356173d00e0774'

function Get-UniqueIds([object[]]$Values) {
    return (@($Values | ForEach-Object { "$_".Trim() } | Where-Object { $_ } | Sort-Object -Unique) -join ',')
}

$census = @{}
foreach ($line in Get-Content -LiteralPath $censusPath) {
    if ($line -match '^\| `([^`]+)` \|') {
        $cells = @($line.Trim().Trim('|').Split('|') | ForEach-Object { $_.Trim().Trim('`') })
        if ($cells.Count -ne 5) { throw "Census row does not contain five cells: $($Matches[1])" }
        $census[$Matches[1]] = [pscustomobject]@{ UsageIds = $cells[3]; FindingIds = $cells[4] }
    }
}

$inventory = Get-Content -LiteralPath $inventoryPath -Raw | ConvertFrom-Json
if ($inventory.commit -ne $expectedCommit -or $inventory.tree -ne $expectedTree) {
    throw 'Source inventory does not identify frozen candidate 3b.'
}
$inventoryFiles = @{}
foreach ($file in $inventory.files) { $inventoryFiles[$file.path] = $file }
$inventoryUsages = @{}
foreach ($usage in $inventory.usages) {
    if ($inventoryUsages.ContainsKey($usage.usage_id)) { throw "Duplicate usage id: $($usage.usage_id)" }
    $inventoryUsages[$usage.usage_id] = $usage
}

$matrixRows = [System.Collections.Generic.List[object]]::new()
foreach ($line in Get-Content -LiteralPath $dispositionsPath) {
    if ($line -match '^\| ([^|]+/.*\.kt) \|') {
        $cells = @($line.Trim().Trim('|').Split('|') | ForEach-Object { $_.Trim().Trim('`') })
        if ($cells.Count -ne 7) { throw "Disposition row has $($cells.Count) cells instead of seven: $($Matches[1])" }
        $matrixRows.Add([pscustomobject]@{ Cells = $cells; Raw = $line })
    }
}
if ($census.Count -ne 56 -or $matrixRows.Count -ne 56) {
    throw "Expected 56 source rows in census and dispositions; got $($census.Count) and $($matrixRows.Count)."
}

$seenPaths = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
$seenFindings = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
$assessmentText = Get-Content -LiteralPath $assessmentPath -Raw
$mismatches = [System.Collections.Generic.List[string]]::new()
foreach ($row in $matrixRows) {
    $cells = $row.Cells
    $path = $cells[0]
    if (-not $seenPaths.Add($path)) { $mismatches.Add("duplicate source path: $path"); continue }
    if (-not $census.ContainsKey($path)) { $mismatches.Add("source absent from census: $path"); continue }
    if (-not $inventoryFiles.ContainsKey($path)) { $mismatches.Add("source absent from candidate inventory: $path"); continue }

    $usageIds = Get-UniqueIds @($cells[4] -split ',\s*')
    $findingIds = Get-UniqueIds @($cells[5] -split ',\s*')
    foreach ($findingId in @($cells[5] -split ',\s*' | Where-Object { $_ })) {
        $seenFindings.Add($findingId) | Out-Null
        if (-not $assessmentText.Contains($findingId)) {
            $mismatches.Add("finding id is absent from assessment: $findingId")
        }
    }
    $censusUsageIds = Get-UniqueIds @($census[$path].UsageIds -split ',\s*')
    $censusFindingIds = Get-UniqueIds @($census[$path].FindingIds -split ',\s*')
    if ($usageIds -ne $censusUsageIds) { $mismatches.Add("usage ids differ from census: $path") }
    if ($findingIds -ne $censusFindingIds) { $mismatches.Add("finding ids differ from census: $path") }

    if ($cells[1].ToLowerInvariant() -ne $inventoryFiles[$path].sha256.ToLowerInvariant()) {
        $mismatches.Add("source digest differs from candidate inventory: $path")
    }
    $inventoryFileUsageIds = Get-UniqueIds @($inventoryFiles[$path].usage_ids)
    if ($usageIds -ne $inventoryFileUsageIds) { $mismatches.Add("usage ids differ from candidate inventory: $path") }

    foreach ($usageId in @($cells[4] -split ',\s*' | Where-Object { $_ })) {
        if (-not $inventoryUsages.ContainsKey($usageId)) {
            $mismatches.Add("usage id is absent from candidate inventory: $usageId")
        } elseif ($inventoryUsages[$usageId].inventory_file -ne $path) {
            $mismatches.Add("usage id points to a different inventory file: $usageId")
        }
    }
    $inventoryFindingIds = Get-UniqueIds @(
        $inventory.usages |
            Where-Object { $_.inventory_file -eq $path } |
            ForEach-Object { $_.finding_ids } |
            ForEach-Object { $_ }
    )
    if ($findingIds -ne $inventoryFindingIds) { $mismatches.Add("finding ids differ from candidate inventory: $path") }
}
if ($seenPaths.Count -ne 56) { $mismatches.Add("unique disposition paths=$($seenPaths.Count)") }
if ($mismatches.Count -gt 0) {
    $mismatches | ForEach-Object { [Console]::Error.WriteLine($_) }
    throw "Crosswalk audit found $($mismatches.Count) mismatches."
}

"Candidate $expectedCommit / $expectedTree"
"Disposition rows: $($matrixRows.Count); census rows: $($census.Count); unique paths: $($seenPaths.Count)"
"Source SHA-256 values, usage IDs, and finding IDs match the census and candidate source inventory: 56/56"
"All usage IDs resolve to the corresponding inventory file; mismatches: 0"
"Distinct disposition finding IDs present in assessment: $($seenFindings.Count)/$($seenFindings.Count)"

