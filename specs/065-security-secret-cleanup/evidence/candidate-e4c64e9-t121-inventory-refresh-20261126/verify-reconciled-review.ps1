[CmdletBinding()]
param([Parameter(Mandatory = $true)][string]$RepositoryRoot)

$ErrorActionPreference = 'Stop'
$feature = Join-Path ([IO.Path]::GetFullPath($RepositoryRoot)) 'specs/065-security-secret-cleanup'
$inventoryPath = Join-Path $feature 'source-inventory.json'
$worklistPath = Join-Path $feature 'evidence/t121-independent-review-worklist-reconciled-candidate-e4c64e9-20261126.csv'
$subsetPath = Join-Path $feature 'evidence/t121-boundary-applicability-review-reconciled-candidate-e4c64e9-20261126.csv'
$responsePath = Join-Path $feature 'evidence/t121-boundary-scope-reviewer-response-candidate-e4c64e9-20261126.md'

$inventory = Get-Content -LiteralPath $inventoryPath -Raw | ConvertFrom-Json
if ($inventory.commit -cne 'e4c64e947bc9d06740c30068d764570d536a2a39' -or
    $inventory.tree -cne 'a8acf6c59230d2a6e69de89d35aaba65d08acabc') {
    throw 'Inventory identity does not match candidate e4c64e9.'
}

$usages = @{}
foreach ($usage in $inventory.usages) {
    if ($usages.ContainsKey($usage.usage_id)) { throw "Duplicate inventory usage $($usage.usage_id)." }
    $usages[$usage.usage_id] = $usage
}
$files = @{}
foreach ($file in $inventory.files) { $files[$file.path] = $file }

$rows = @(Import-Csv -LiteralPath $worklistPath)
if ($rows.Count -ne 637 -or $rows.Count -ne $inventory.usages.Count) {
    throw "Expected 637 review rows matching inventory; found $($rows.Count) / $($inventory.usages.Count)."
}
$reviewFields = @(
    'reviewer_disposition',
    'reviewed_candidate_source_and_test_hashes',
    'assertion_by_applicable_terminal_outcome',
    'uncovered_outcomes_or_runtime_gaps',
    'inapplicability_rationale',
    'reviewer_name_and_date'
)
$canonicalFields = [ordered]@{
    symbol = 'symbol'
    application_owner = 'application_owner'
    borrowers = 'borrowers'
    classification_ids = 'classification_ids'
    boundary_ids = 'boundary_ids'
    requirement_ids = 'requirement_ids'
    terminal_events = 'acquisition_terminal_events'
    recorded_revision = 'revision'
    recorded_status = 'status'
    prior_assessor = 'assessor'
}
$seen = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$reviewErrors = [Collections.Generic.List[string]]::new()
foreach ($row in $rows) {
    if (-not $seen.Add($row.usage_id)) { $reviewErrors.Add("duplicate:$($row.usage_id)"); continue }
    if (-not $usages.ContainsKey($row.usage_id)) { $reviewErrors.Add("unknown:$($row.usage_id)"); continue }
    $usage = $usages[$row.usage_id]
    if ($row.source_path -cne $usage.inventory_file -or -not $files.ContainsKey($row.source_path) -or
        $row.candidate_source_sha256 -cne $files[$row.source_path].sha256) {
        $reviewErrors.Add("source-or-hash:$($row.usage_id)")
    }
    foreach ($field in $canonicalFields.Keys) {
        $expected = $usage.($canonicalFields[$field])
        if ($expected -is [array]) { $expected = $expected -join ' ; ' }
        if ([string]$row.$field -cne [string]$expected) { $reviewErrors.Add("metadata:$($row.usage_id):$field") }
    }
    if ($row.reviewer_disposition -notin @('Accept', 'Accept with limitation', 'Needs correction', 'Unable to conclude')) {
        $reviewErrors.Add("invalid-disposition:$($row.usage_id)")
    }
    foreach ($field in $reviewFields) {
        if ([string]::IsNullOrWhiteSpace($row.$field)) { $reviewErrors.Add("missing-review-field:$($row.usage_id):$field") }
    }
}
if ($reviewErrors.Count -gt 0) { throw "Reviewed worklist integrity errors: $($reviewErrors -join ', ')" }

$subset = @(Import-Csv -LiteralPath $subsetPath)
$expectedSubset = @($rows | Where-Object { [string]::IsNullOrWhiteSpace($_.boundary_ids) })
if ($expectedSubset.Count -ne 497 -or $subset.Count -ne $expectedSubset.Count) {
    throw "Expected 497 blank-boundary rows in subset; found $($expectedSubset.Count) / $($subset.Count)."
}
$rowsById = @{}
foreach ($row in $rows) { $rowsById[$row.usage_id] = $row }
$subsetIds = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach ($row in $subset) {
    if (-not $subsetIds.Add($row.usage_id) -or -not $rowsById.ContainsKey($row.usage_id)) {
        throw "Duplicate or unknown subset row $($row.usage_id)."
    }
    $source = $rowsById[$row.usage_id]
    foreach ($field in $row.PSObject.Properties.Name) {
        if ([string]$row.$field -cne [string]$source.$field) { throw "Subset copy differs from full worklist: $($row.usage_id):$field" }
    }
    if (-not [string]::IsNullOrWhiteSpace($row.boundary_ids)) { throw "Nonblank boundary in subset: $($row.usage_id)." }
}
if ($subsetIds.Count -ne $expectedSubset.Count) { throw 'Subset does not cover every blank-boundary row.' }

$expectedDisputedIds = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach ($line in Get-Content -LiteralPath $responsePath) {
    $match = [regex]::Match($line, '^\|\s*`(?<id>U-[^`]+)`')
    if ($match.Success -and $line.Contains('CLS-ERR-001')) { [void]$expectedDisputedIds.Add($match.Groups['id'].Value) }
}
$actualDisputed = @($rows | Where-Object { $_.uncovered_outcomes_or_runtime_gaps -match 'BND-ERR-001 Not applicable per independent row review' })
if ($expectedDisputedIds.Count -ne 24 -or $actualDisputed.Count -ne 24) {
    throw "Expected 24 disputed BND-ERR-001 rows; response=$($expectedDisputedIds.Count), matrix=$($actualDisputed.Count)."
}
foreach ($id in $expectedDisputedIds) {
    if (-not $rowsById.ContainsKey($id)) { throw "Reviewer response row missing from worklist: $id" }
    $row = $rowsById[$id]
    if ($row.reviewer_disposition -ne 'Accept with limitation' -or $row.boundary_ids -match 'BND-ERR-001' -or
        $row.uncovered_outcomes_or_runtime_gaps -notmatch 'BND-ERR-001 Not applicable per independent row review') {
        throw "BND-ERR-001 disposition mismatch for $id."
    }
}
$notAccepted = @($rows | Where-Object { $_.reviewer_disposition -ne 'Accept with limitation' })
if ($notAccepted.Count -ne 0) { throw "Expected all rows accepted with limitation; found $($notAccepted.Count) other dispositions." }

"Candidate=$($inventory.commit) / $($inventory.tree)"
"Reviewed rows=$($rows.Count); unique=$($seen.Count); source/hash/metadata/reviewer errors=0"
"Blank-boundary rows=$($expectedSubset.Count); subset rows=$($subset.Count); copied-row mismatches=0"
"Accept with limitation=$($rows.Count); BND-ERR-001 Not applicable=$($expectedDisputedIds.Count)"
"Worklist SHA-256=$((Get-FileHash -LiteralPath $worklistPath -Algorithm SHA256).Hash)"
"Subset SHA-256=$((Get-FileHash -LiteralPath $subsetPath -Algorithm SHA256).Hash)"
"Reviewer response SHA-256=$((Get-FileHash -LiteralPath $responsePath -Algorithm SHA256).Hash)"
