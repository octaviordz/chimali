[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$RepositoryRoot,
    [Parameter(Mandatory=$true)][string]$CandidateRoot,
    [string]$CandidateRevision='3b349c903db7fa495133d29e71d9ebc802980ef0',
    [string]$CandidateTree='ea09d615a0386bf9ac4aef64b3356173d00e0774'
)
$ErrorActionPreference='Stop'
$RepositoryRoot=[IO.Path]::GetFullPath($RepositoryRoot)
$CandidateRoot=[IO.Path]::GetFullPath($CandidateRoot)
$inventoryPath=Join-Path $RepositoryRoot 'specs/065-security-secret-cleanup/source-inventory.json'
$inventory=Get-Content -LiteralPath $inventoryPath -Raw|ConvertFrom-Json
$head=(& git -C $CandidateRoot rev-parse HEAD).Trim()
$tree=(& git -C $CandidateRoot rev-parse 'HEAD^{tree}').Trim()
if($head -cne $CandidateRevision -or $tree -cne $CandidateTree){throw "Candidate identity mismatch: $head / $tree"}
$dirty=@(& git -C $CandidateRoot status --porcelain)
if($dirty.Count -gt 0){throw 'Candidate worktree must be clean for source-identity verification.'}
if($inventory.commit -cne $CandidateRevision -or $inventory.tree -cne $CandidateTree){throw 'Inventory declaration does not match the frozen candidate.'}
$settingsPath=Join-Path $CandidateRoot 'settings.gradle.kts'
$settingsModules=@([regex]::Matches((Get-Content $settingsPath -Raw),'(?m)^\s*include\("(?<path>:[^"]+)"\)')|ForEach-Object{$_.Groups['path'].Value.Replace(':','/').TrimStart('/') }|Sort-Object -Unique)
$inventoryModules=@($inventory.modules|ForEach-Object{([string]$_).Replace('\\','/').TrimStart('/')}|Sort-Object -Unique)
$moduleDiff=@(@($settingsModules|Where-Object{$_ -notin $inventoryModules})+@($inventoryModules|Where-Object{$_ -notin $settingsModules}))
if($moduleDiff.Count -gt 0){throw "Configured source modules differ from settings.gradle.kts: $($moduleDiff -join ', ')"}
$clsPath=Join-Path $RepositoryRoot 'docs/security/data-classification.md'
$bndPath=Join-Path $RepositoryRoot 'docs/security/platform-text-boundaries.md'
$canonicalCls=@([regex]::Matches((Get-Content $clsPath -Raw),'\*\*(?<id>CLS-[A-Z]+-\d{3})\*\*')|ForEach-Object{$_.Groups['id'].Value}|Sort-Object -Unique)
$canonicalBnd=@([regex]::Matches((Get-Content $bndPath -Raw),'\*\*(?<id>BND-[A-Z]+-\d{3})\*\*')|ForEach-Object{$_.Groups['id'].Value}|Sort-Object -Unique)
$missing=[Collections.Generic.List[string]]::new();$mismatch=[Collections.Generic.List[string]]::new();$fileMap=@{}
$duplicatePaths=@($inventory.files|Group-Object path|Where-Object{$_.Count -gt 1})
foreach($file in $inventory.files){$fileMap[$file.path]=$file;$candidatePath=Join-Path $CandidateRoot $file.path.Replace('/',[IO.Path]::DirectorySeparatorChar);if(-not(Test-Path -LiteralPath $candidatePath -PathType Leaf)){$missing.Add($file.path);continue};$hash=(Get-FileHash -LiteralPath $candidatePath -Algorithm SHA256).Hash;if($hash -ine $file.sha256){$mismatch.Add($file.path)}}
$usageMap=@{};$linkErrors=[Collections.Generic.List[string]]::new();$invalidRefs=[Collections.Generic.List[string]]::new();$missingOwner=[Collections.Generic.List[string]]::new()
foreach($usage in $inventory.usages){if($usageMap.ContainsKey($usage.usage_id)){$linkErrors.Add("duplicate usage $($usage.usage_id)")};$usageMap[$usage.usage_id]=$usage;if(-not $fileMap.ContainsKey($usage.inventory_file)){$linkErrors.Add("missing file $($usage.usage_id)")}elseif($usage.usage_id -notin $fileMap[$usage.inventory_file].usage_ids){$linkErrors.Add("missing reverse link $($usage.usage_id)")};if(-not $usage.classification_ids -or [string]::IsNullOrWhiteSpace($usage.application_owner)){$missingOwner.Add($usage.usage_id)};foreach($id in $usage.classification_ids){if($id -notin $canonicalCls){$invalidRefs.Add("$($usage.usage_id):$id")}};foreach($id in $usage.boundary_ids){if($id -notin $canonicalBnd){$invalidRefs.Add("$($usage.usage_id):$id")}}}
foreach($file in $inventory.files){foreach($id in $file.usage_ids){if(-not $usageMap.ContainsKey($id) -or $usageMap[$id].inventory_file -cne $file.path){$linkErrors.Add("bad file back-link $($file.path):$id")}}}
$historical=@($inventory.usages|Where-Object{$_.revision -notmatch [regex]::Escape($CandidateRevision)}|ForEach-Object{$_.usage_id})
$candidateRows=@($inventory.usages|Where-Object{$_.revision -match [regex]::Escape($CandidateRevision)})
$gapPath=Join-Path $RepositoryRoot 'specs/065-security-secret-cleanup/evidence/owner-outcome-gap-register-candidate-3b349c-20261122.md'
$gapIds=@(Get-Content $gapPath|Where-Object{$_ -match '^\| U-'}|ForEach-Object{($_.Trim('|').Split('|')[0]).Trim()}|Sort-Object -Unique)
$gapStill=@($gapIds|Where-Object{$_ -in $historical});$promoted=@($gapIds|Where-Object{$_ -notin $historical});$historicalMissing=@($historical|Where-Object{$_ -notin $gapIds})
$inventoryHash=(Get-FileHash $inventoryPath -Algorithm SHA256).Hash
@(
"Candidate commit=$head"
"Candidate tree=$tree"
"Inventory SHA-256=$inventoryHash"
"Configured inventory modules=$(@($inventory.modules).Count); settings modules=$($settingsModules.Count); module differences=$($moduleDiff.Count)"
"Duplicate source paths=$($duplicatePaths.Count)"
"Inventory files=$($inventory.files.Count); missing in frozen candidate=$($missing.Count); source-hash mismatches=$($mismatch.Count)"
"Usage rows=$($inventory.usages.Count); usage/file link errors=$($linkErrors.Count); missing owner/classification=$($missingOwner.Count)"
"Canonical classifications=$($canonicalCls.Count); used classifications=$(@($inventory.usages.classification_ids|ForEach-Object{$_}|Sort-Object -Unique).Count); invalid references=$($invalidRefs.Count)"
"Canonical boundaries=$($canonicalBnd.Count); used boundaries=$(@($inventory.usages.boundary_ids|ForEach-Object{$_}|Sort-Object -Unique).Count); invalid references included above=$($invalidRefs.Count)"
"Candidate-revision usages=$($candidateRows.Count); historical-revision usages=$($historical.Count)"
"Prior outcome-gap register rows=$($gapIds.Count); still historical=$($gapStill.Count); now candidate-revision=$($promoted.Count); current historical rows absent from prior gap register=$($historicalMissing.Count)"
"Promoted from prior gap register=$($promoted -join ', ')"
"Dormant unused classifications=$(@($canonicalCls|Where-Object{$_ -notin @($inventory.usages.classification_ids|ForEach-Object{$_})}) -join ', ')"
"Dormant unused boundaries=$(@($canonicalBnd|Where-Object{$_ -notin @($inventory.usages.boundary_ids|ForEach-Object{$_})}) -join ', ')"
'Classification | active usages | statuses with open/unverified language | evidence IDs with test/assertion cue'
foreach($id in $canonicalCls){$rows=@($inventory.usages|Where-Object{$id -in $_.classification_ids});$open=@($rows|Where-Object{$_.status -match '(?i)open|remain|unverified|unresolved'}).Count;$testRefs=@($rows|Where-Object{($_.evidence_ids -join ' ') -match '(?i)test|regression|assertion|instrumentation'}).Count;"$id | $($rows.Count) | $open | $testRefs"}
'Boundary | active usages | statuses with open/unverified language | evidence IDs with test/assertion cue'
foreach($id in $canonicalBnd){$rows=@($inventory.usages|Where-Object{$id -in $_.boundary_ids});$open=@($rows|Where-Object{$_.status -match '(?i)open|remain|unverified|unresolved'}).Count;$testRefs=@($rows|Where-Object{($_.evidence_ids -join ' ') -match '(?i)test|regression|assertion|instrumentation'}).Count;"$id | $($rows.Count) | $open | $testRefs"}
) | ForEach-Object { Write-Output $_ }
if($missing.Count -or $mismatch.Count -or $linkErrors.Count -or $invalidRefs.Count -or $missingOwner.Count){exit 1}
