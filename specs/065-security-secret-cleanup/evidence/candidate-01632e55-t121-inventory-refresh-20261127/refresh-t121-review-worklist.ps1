[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$RepositoryRoot,
    [Parameter(Mandatory = $true)][string]$CandidateRoot,
    [Parameter(Mandatory = $true)][string]$CandidateRevision,
    [Parameter(Mandatory = $true)][string]$CandidateTree,
    [Parameter(Mandatory = $true)][string]$OutputDirectory
)

$ErrorActionPreference = 'Stop'
$repository = [IO.Path]::GetFullPath($RepositoryRoot)
$candidate = [IO.Path]::GetFullPath($CandidateRoot)
$output = [IO.Path]::GetFullPath($OutputDirectory)
$feature = Join-Path $repository 'specs/065-security-secret-cleanup'
$inventoryPath = Join-Path $feature 'source-inventory.json'
$worklistPath = Join-Path $feature 'evidence/t121-independent-review-worklist-reconciled-candidate-e4c64e9-20261126.csv'
$expectedCommit = (& git -C $candidate rev-parse HEAD).Trim()
$actualTree = (& git -C $candidate rev-parse 'HEAD^{tree}').Trim()
$candidateShort = $CandidateRevision.Substring(0, 8)
if ($LASTEXITCODE -ne 0 -or $expectedCommit -cne $CandidateRevision -or $actualTree -cne $CandidateTree) {
    throw "Candidate identity mismatch: $expectedCommit / $actualTree"
}
if (@(& git -C $candidate status --porcelain).Count -ne 0) { throw 'Candidate checkout must be clean.' }

New-Item -ItemType Directory -Path $output -Force | Out-Null
$inventory = Get-Content -LiteralPath $inventoryPath -Raw | ConvertFrom-Json -Depth 100
$priorWorklist = @(Import-Csv -LiteralPath $worklistPath)
$inventory.commit = $CandidateRevision
$inventory.tree = $CandidateTree
$settings = Get-Content -LiteralPath (Join-Path $candidate 'settings.gradle.kts') -Raw
$inventory.modules = @([regex]::Matches($settings, '(?m)^\s*include\("(?<path>:[^"]+)"\)') | ForEach-Object { $_.Groups['path'].Value.Replace(':', '/').TrimStart('/') })

$removedUsageIds = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$files = [Collections.Generic.List[object]]::new()
foreach ($file in $inventory.files) {
    $sourcePath = Join-Path $candidate $file.path.Replace('/', [IO.Path]::DirectorySeparatorChar)
    if (-not (Test-Path -LiteralPath $sourcePath -PathType Leaf)) {
        foreach ($usageId in @($file.usage_ids)) { [void]$removedUsageIds.Add([string]$usageId) }
        continue
    }
    $file.sha256 = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $files.Add($file)
}

$newNoUseFiles = @(
    @{ Path = 'core/bluetooth/build.gradle.kts'; SourceSet = 'buildConfiguration'; Platform = 'android'; Rationale = 'Build configuration for the reintroduced constants-only module; no credential, key, vault, user-input or diagnostic value handling. Independent scope review requested.' },
    @{ Path = 'core/bluetooth/src/iosMain/README.md'; SourceSet = 'documentation'; Platform = 'documentation'; Rationale = 'Placeholder documentation only; no executable iOS owner, sensitive value or runtime boundary. Independent scope review requested.' },
    @{ Path = 'core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/util/BluetoothHidConstants.kt'; SourceSet = 'main'; Platform = 'android'; Rationale = 'Contains a fixed generic HID report descriptor only; no credential, key, vault payload, user-controlled value or diagnostic sink. Independent classification review requested.' },
    @{ Path = 'core/bluetooth/src/test/kotlin/com/chimali/core/bluetooth/util/BluetoothHidConstantsTest.kt'; SourceSet = 'test'; Platform = 'test'; Rationale = 'Asserts the fixed generic descriptor fixture; no sensitive input or external sink. Independent scope review requested.' }
)
foreach ($entry in $newNoUseFiles) {
    $sourcePath = Join-Path $candidate $entry.Path.Replace('/', [IO.Path]::DirectorySeparatorChar)
    if (-not (Test-Path -LiteralPath $sourcePath -PathType Leaf)) { throw "Expected new candidate file is absent: $($entry.Path)" }
    $files.Add([pscustomobject][ordered]@{
        path = $entry.Path
        sha256 = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
        source_set = $entry.SourceSet
        platform = $entry.Platform
        disposition = 'Assessed-no-relevant-usage'
        rationale = $entry.Rationale
        usage_ids = @()
    })
}
$inventory.files = @($files | Sort-Object path)
$inventory.usages = @($inventory.usages | Where-Object { -not $removedUsageIds.Contains([string]$_.usage_id) })

$fileMap = @{}
foreach ($file in $inventory.files) { $fileMap[[string]$file.path] = $file }
$rows = [Collections.Generic.List[object]]::new()
$removedRows = [Collections.Generic.List[object]]::new()
$reviewFields = @(
    'reviewer_disposition',
    'reviewed_candidate_source_and_test_hashes',
    'assertion_by_applicable_terminal_outcome',
    'uncovered_outcomes_or_runtime_gaps',
    'inapplicability_rationale',
    'reviewer_name_and_date'
)
foreach ($row in $priorWorklist) {
    if ($removedUsageIds.Contains([string]$row.usage_id)) { $removedRows.Add($row); continue }
    if (-not $fileMap.ContainsKey([string]$row.source_path)) { throw "Active worklist source is not inventoried: $($row.source_path)" }
    $oldHash = [string]$row.candidate_source_sha256
    $newHash = [string]$fileMap[[string]$row.source_path].sha256
    $row.candidate_source_sha256 = $newHash
    if ($oldHash -cne $newHash) {
        foreach ($field in $reviewFields) { $row.$field = '' }
        $row.revision_scope = "$candidateShort candidate source hash updated; independent reassessment required because this source changed since the reviewed e4 candidate."
    } else {
        $row.revision_scope = "$candidateShort candidate source hash verified; e4 reviewer disposition carried forward pending independent refresh confirmation."
    }
    $rows.Add($row)
}

$inventoryIds = @($inventory.usages | ForEach-Object { [string]$_.usage_id } | Sort-Object)
$worklistIds = @($rows | ForEach-Object { [string]$_.usage_id } | Sort-Object)
if ($inventoryIds.Count -ne $inventory.usages.Count -or $worklistIds.Count -ne $rows.Count) { throw 'Duplicate candidate usage IDs detected.' }
if (($inventoryIds -join "`n") -cne ($worklistIds -join "`n")) { throw 'Candidate inventory/worklist usage IDs differ.' }
$subset = @($rows | Where-Object { [string]::IsNullOrWhiteSpace($_.boundary_ids) })
$pending = @($rows | Where-Object { [string]::IsNullOrWhiteSpace($_.reviewer_disposition) })

$jsonPath = Join-Path $output 'source-inventory.json'
$worklistOutput = Join-Path $output 't121-independent-review-worklist.csv'
$subsetOutput = Join-Path $output 't121-blank-boundary-review-subset.csv'
$removedOutput = Join-Path $output 't121-removed-usage-rows.csv'
[IO.File]::WriteAllText($jsonPath, (ConvertTo-Json -InputObject $inventory -Depth 100) + "`n", [Text.UTF8Encoding]::new($false))
@($rows) | Export-Csv -LiteralPath $worklistOutput -NoTypeInformation -Encoding UTF8
@($subset) | Export-Csv -LiteralPath $subsetOutput -NoTypeInformation -Encoding UTF8
@($removedRows) | Export-Csv -LiteralPath $removedOutput -NoTypeInformation -Encoding UTF8

$changedRows = @($rows | Where-Object { $_.reviewer_disposition -eq '' })
"Candidate=$CandidateRevision / $CandidateTree"
"Modules=$($inventory.modules.Count); files=$($inventory.files.Count); usages=$($inventory.usages.Count)"
"Worklist=$($rows.Count); unchanged reviewer dispositions=$($rows.Count - $changedRows.Count); pending changed-source rows=$($changedRows.Count); removed rows=$($removedRows.Count); blank-boundary subset=$($subset.Count)"
"Inventory SHA-256=$((Get-FileHash -LiteralPath $jsonPath -Algorithm SHA256).Hash)"
"Worklist SHA-256=$((Get-FileHash -LiteralPath $worklistOutput -Algorithm SHA256).Hash)"
"Subset SHA-256=$((Get-FileHash -LiteralPath $subsetOutput -Algorithm SHA256).Hash)"
