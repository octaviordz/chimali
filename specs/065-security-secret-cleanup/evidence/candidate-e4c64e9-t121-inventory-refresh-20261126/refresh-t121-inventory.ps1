[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$RepositoryRoot,
    [Parameter(Mandatory = $true)][string]$CandidateRoot
)

$ErrorActionPreference = 'Stop'
$repository = [IO.Path]::GetFullPath($RepositoryRoot)
$candidate = [IO.Path]::GetFullPath($CandidateRoot)
$feature = Join-Path $repository 'specs/065-security-secret-cleanup'
$evidence = Join-Path $feature 'evidence'
$candidateCommit = 'e4c64e947bc9d06740c30068d764570d536a2a39'
$candidateTree = 'a8acf6c59230d2a6e69de89d35aaba65d08acabc'
$priorCommit = 'b41c83873dc8d0757b7c63cdc245e6c86aa46e50'
$priorTree = 'ee52684caf24655f8609de90aecf211e3bad02a4'
$inventoryPath = Join-Path $feature 'source-inventory.json'
$oldWorklistPath = Join-Path $evidence 't121-independent-review-worklist-candidate-b41c8387-20261126.csv'
$worklistPath = Join-Path $evidence 't121-independent-review-worklist-candidate-e4c64e9-20261126.csv'
$subsetPath = Join-Path $evidence 't121-boundary-applicability-review-candidate-e4c64e9-20261126.csv'
$allowedRemoved = @(
    'core/bluetooth/build.gradle.kts',
    'core/bluetooth/src/iosMain/README.md',
    'core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/util/BluetoothHidConstants.kt'
)

$head = (& git -C $candidate rev-parse HEAD).Trim()
$tree = (& git -C $candidate rev-parse 'HEAD^{tree}').Trim()
if ($head -cne $candidateCommit -or $tree -cne $candidateTree) {
    throw "Candidate identity mismatch: $head / $tree"
}
if (@(& git -C $candidate status --porcelain).Count -gt 0) {
    throw 'Candidate worktree must be clean before inventory refresh.'
}

$inventory = Get-Content -LiteralPath $inventoryPath -Raw | ConvertFrom-Json
if ($inventory.commit -cne $priorCommit -or $inventory.tree -cne $priorTree) {
    throw 'Expected the b41c8387 inventory as the refresh input.'
}
$removedRecords = [Collections.Generic.List[string]]::new()
$fileRecords = [Collections.Generic.List[object]]::new()
foreach ($file in $inventory.files) {
    $candidatePath = Join-Path $candidate $file.path.Replace('/', [IO.Path]::DirectorySeparatorChar)
    if (-not (Test-Path -LiteralPath $candidatePath -PathType Leaf)) {
        if ($file.path -notin $allowedRemoved) {
            throw "Unexpected inventory source absent from candidate: $($file.path)"
        }
        if (@($file.usage_ids).Count -gt 0) {
            throw "Cannot remove source with classified usages: $($file.path)"
        }
        $removedRecords.Add($file.path)
        continue
    }
    $file.sha256 = (Get-FileHash -LiteralPath $candidatePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $fileRecords.Add($file)
}
if (@($allowedRemoved | Where-Object { $_ -notin $removedRecords }).Count -gt 0) {
    throw 'Not all expected Bluetooth project files were removed from the inventory scope.'
}

$settings = Get-Content -LiteralPath (Join-Path $candidate 'settings.gradle.kts') -Raw
$modules = @(
    [regex]::Matches($settings, '(?m)^\s*include\("(?<path>:[^"]+)"\)') |
        ForEach-Object { $_.Groups['path'].Value.Replace(':', '/').TrimStart('/') }
)
$priorModules = @($inventory.modules)
$inventory.modules = $modules
$inventory.files = @($fileRecords)
$inventory.commit = $candidateCommit
$inventory.tree = $candidateTree

$fileMap = @{}
foreach ($file in $inventory.files) { $fileMap[$file.path] = $file }
$rows = @(Import-Csv -LiteralPath $oldWorklistPath)
$scope = 'candidate-e4c64e9 source hash verified; independent semantic owner/outcome review pending'
foreach ($row in $rows) {
    if (-not $fileMap.ContainsKey($row.source_path)) {
        throw "Worklist source missing from refreshed inventory: $($row.source_path)"
    }
    $row.candidate_source_sha256 = $fileMap[$row.source_path].sha256
    $row.revision_scope = $scope
}
if ($rows.Count -ne $inventory.usages.Count) {
    throw "Worklist row count differs from inventory usages: $($rows.Count) / $($inventory.usages.Count)"
}
$subset = @($rows | Where-Object { [string]::IsNullOrWhiteSpace($_.boundary_ids) })

$json = ConvertTo-Json -InputObject $inventory -Depth 100
[IO.File]::WriteAllText($inventoryPath, $json + "`n", [Text.UTF8Encoding]::new($false))
$rows | Export-Csv -LiteralPath $worklistPath -NoTypeInformation -Encoding UTF8
$subset | Export-Csv -LiteralPath $subsetPath -NoTypeInformation -Encoding UTF8

"Candidate=$candidateCommit / $candidateTree"
"Prior modules=$($priorModules.Count); candidate modules=$($modules.Count)"
"Removed zero-usage source records=$($removedRecords.Count): $($removedRecords -join ', ')"
"Inventory files=$($inventory.files.Count); usage rows=$($inventory.usages.Count)"
"Worklist rows=$($rows.Count); blank-boundary subset=$($subset.Count)"
"Reviewer fields populated=$(@($rows | Where-Object { -not [string]::IsNullOrWhiteSpace($_.reviewer_name_and_date) }).Count)"
"Inventory SHA-256=$((Get-FileHash $inventoryPath -Algorithm SHA256).Hash)"
"Worklist SHA-256=$((Get-FileHash $worklistPath -Algorithm SHA256).Hash)"
"Boundary subset SHA-256=$((Get-FileHash $subsetPath -Algorithm SHA256).Hash)"
