[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$CandidateRoot,
    [Parameter(Mandatory = $true)][string]$CandidateRevision,
    [Parameter(Mandatory = $true)][string]$CandidateTree,
    [Parameter(Mandatory = $true)][string]$EvidenceDirectory
)

$ErrorActionPreference = 'Stop'
$candidate = [IO.Path]::GetFullPath($CandidateRoot)
$evidence = [IO.Path]::GetFullPath($EvidenceDirectory)
if ((& git -C $candidate rev-parse HEAD).Trim() -cne $CandidateRevision) { throw 'Candidate commit mismatch.' }
if ((& git -C $candidate rev-parse 'HEAD^{tree}').Trim() -cne $CandidateTree) { throw 'Candidate tree mismatch.' }
if (@(& git -C $candidate status --porcelain).Count -ne 0) { throw 'Candidate checkout is not clean.' }

$inventory = Get-Content -LiteralPath (Join-Path $evidence 'source-inventory.json') -Raw | ConvertFrom-Json -Depth 100
$rows = @(Import-Csv -LiteralPath (Join-Path $evidence 't121-independent-review-worklist.csv'))
$subset = @(Import-Csv -LiteralPath (Join-Path $evidence 't121-blank-boundary-review-subset.csv'))
$removed = @(Import-Csv -LiteralPath (Join-Path $evidence 't121-removed-usage-rows.csv'))
if ($inventory.commit -cne $CandidateRevision -or $inventory.tree -cne $CandidateTree) { throw 'Inventory identity mismatch.' }

$moduleLines = @(& git -C $candidate show "$CandidateRevision`:settings.gradle.kts" | Select-String -Pattern '^\s*include\("(?<path>:[^"]+)"\)')
$modules = @($moduleLines | ForEach-Object { $_.Matches[0].Groups['path'].Value.Replace(':', '/').TrimStart('/') } | Sort-Object)
if (($modules -join "`n") -cne (@($inventory.modules | Sort-Object) -join "`n")) { throw 'Inventory module list does not match candidate settings.' }

$fileMap = @{}
foreach ($file in $inventory.files) {
    if ($fileMap.ContainsKey([string]$file.path)) { throw "Duplicate inventory path: $($file.path)" }
    $fileMap[[string]$file.path] = $file
    $fullPath = Join-Path $candidate ([string]$file.path).Replace('/', [IO.Path]::DirectorySeparatorChar)
    if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) { throw "Missing candidate inventory source: $($file.path)" }
    $actual = (Get-FileHash -LiteralPath $fullPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -cne [string]$file.sha256) { throw "Source hash mismatch: $($file.path)" }
}

$usageMap = @{}
foreach ($usage in $inventory.usages) {
    $id = [string]$usage.usage_id
    if ($usageMap.ContainsKey($id)) { throw "Duplicate usage ID: $id" }
    $usageMap[$id] = $usage
    if (-not $fileMap.ContainsKey([string]$usage.inventory_file)) { throw "Usage source is not inventoried: $id" }
    if ($id -notin @($fileMap[[string]$usage.inventory_file].usage_ids)) { throw "Missing reciprocal file link: $id" }
}
foreach ($file in $inventory.files) {
    foreach ($id in @($file.usage_ids)) {
        if (-not $usageMap.ContainsKey([string]$id)) { throw "File links to absent usage: $($file.path) / $id" }
        if ([string]$usageMap[[string]$id].inventory_file -cne [string]$file.path) { throw "Usage/file path mismatch: $id" }
    }
}

if ($rows.Count -ne 637 -or $inventory.usages.Count -ne 637) { throw "Expected 637 candidate rows; found $($rows.Count) / $($inventory.usages.Count)." }
if ($removed.Count -ne 0) { throw 'Unexpected removed-source disposition record.' }
$seenRows = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$pending = [Collections.Generic.List[object]]::new()
foreach ($row in $rows) {
    if (-not $seenRows.Add([string]$row.usage_id)) { throw "Duplicate review row: $($row.usage_id)" }
    if (-not $usageMap.ContainsKey([string]$row.usage_id)) { throw "Unknown review row: $($row.usage_id)" }
    $usage = $usageMap[[string]$row.usage_id]
    if ([string]$row.source_path -cne [string]$usage.inventory_file) { throw "Source path mismatch: $($row.usage_id)" }
    if ([string]$row.candidate_source_sha256 -cne [string]$fileMap[[string]$row.source_path].sha256) { throw "Candidate hash mismatch: $($row.usage_id)" }
    if ([string]::IsNullOrWhiteSpace([string]$row.reviewer_disposition)) { $pending.Add($row) }
}
if ($pending.Count -ne 11) { throw "Expected 11 changed-source rows pending review; found $($pending.Count)." }
if ($subset.Count -ne 497) { throw "Expected 497 blank-boundary rows; found $($subset.Count)." }
$subsetIds = @($subset | ForEach-Object { [string]$_.usage_id } | Sort-Object)
$expectedSubsetIds = @($rows | Where-Object { [string]::IsNullOrWhiteSpace([string]$_.boundary_ids) } | ForEach-Object { [string]$_.usage_id } | Sort-Object)
if (($subsetIds -join "`n") -cne ($expectedSubsetIds -join "`n")) { throw 'Blank-boundary subset does not match the full worklist.' }

"Candidate=$CandidateRevision / $CandidateTree"
"Modules=$($modules.Count); inventory files=$($inventory.files.Count); usages/worklist rows=$($inventory.usages.Count)"
"Reviewed dispositions carried forward=$($rows.Count - $pending.Count); changed-source rows pending=$($pending.Count); removed source rows=$($removed.Count)"
"Blank-boundary subset=$($subset.Count); source hashes and reciprocal links=verified; duplicate/missing rows=0"



