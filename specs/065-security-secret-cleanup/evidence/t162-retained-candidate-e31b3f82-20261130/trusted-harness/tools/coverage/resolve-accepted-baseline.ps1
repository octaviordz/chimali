[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$EvidenceRoot,
    [Parameter(Mandatory = $true)][string]$CandidateBundle,
    [Parameter(Mandatory = $true)][string]$ExpectedTargetCommit,
    [Parameter(Mandatory = $false)][switch]$ComparisonOnlyTransformedTarget
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'coverage-common.ps1')

try {
    foreach ($entry in @(@{ Value = $EvidenceRoot; Name = 'EvidenceRoot' }, @{ Value = $CandidateBundle; Name = 'CandidateBundle' })) {
        if (-not [System.IO.Path]::IsPathRooted($entry.Value)) { throw "$($entry.Name) must be an absolute path" }
    }
    if ($ExpectedTargetCommit -notmatch '^[0-9a-fA-F]{40}([0-9a-fA-F]{24})?$') { throw 'ExpectedTargetCommit must be a full commit SHA' }
    $root = [System.IO.Path]::GetFullPath($EvidenceRoot).TrimEnd('\', '/')
    $candidateRoot = [System.IO.Path]::GetFullPath($CandidateBundle).TrimEnd('\', '/')
    $indexPath = Join-Path (Join-Path $root 'baselines') 'current.json'
    if (-not (Test-Path -LiteralPath $indexPath -PathType Leaf)) { throw 'Accepted baseline index is missing from the trusted evidence checkout' }
    $index = Read-SafeJson -Path $indexPath
    $isTransformedAcceptedBaseline = [string]$index.provenance -ceq 'TransformedTargetComparison'
    if ($isTransformedAcceptedBaseline -and -not $ComparisonOnlyTransformedTarget) {
        throw 'Transformed accepted baseline requires explicit comparison-only resolution'
    }
    if ($ComparisonOnlyTransformedTarget -and -not $isTransformedAcceptedBaseline) {
        throw 'Comparison-only transformed-target resolution requires TransformedTargetComparison provenance'
    }
    $relativeBundle = [string]$index.bundle_path
    if ([string]::IsNullOrWhiteSpace($relativeBundle) -or [System.IO.Path]::IsPathRooted($relativeBundle) -or $relativeBundle -match '(^|[/\\])\.\.([/\\]|$)') {
        throw 'Accepted baseline bundle_path is not a contained relative path'
    }
    $baselineRoot = [System.IO.Path]::GetFullPath((Join-Path $root $relativeBundle))
    $rootPrefix = $root + [System.IO.Path]::DirectorySeparatorChar
    if (-not $baselineRoot.StartsWith($rootPrefix, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Accepted baseline bundle escapes the trusted evidence checkout' }
    $baselineManifestPath = Join-Path $baselineRoot 'manifest.json'
    $candidateManifestPath = Join-Path $candidateRoot 'manifest.json'
    if (-not (Test-Path -LiteralPath $baselineManifestPath -PathType Leaf) -or -not (Test-Path -LiteralPath $candidateManifestPath -PathType Leaf)) {
        throw 'Candidate or accepted baseline manifest is missing'
    }
    $baselineManifest = Read-SafeJson -Path $baselineManifestPath
    $candidateManifest = Read-SafeJson -Path $candidateManifestPath
    if ([string]$index.run_id -cne [string]$baselineManifest.run_id) { throw 'Accepted baseline index run_id does not match its bundle manifest' }
    $baselineSourceCommit = [string]$baselineManifest.git.source_commit
    if ([string]$index.provenance -ceq 'TransformedTargetComparison' -or $baselineSourceCommit -cne $ExpectedTargetCommit) {
        $transform = $baselineManifest.git.target_transform
        $transformCheck = if ($transform) { Test-TargetTransformRecord -Record $transform } else { @{ IsValid = $false; Errors = @('Transform record is missing') } }
        $resolutionPath = Join-Path $baselineRoot 'toolchain-resolution.txt'
        $resolutionArtifact = @($baselineManifest.artifacts | Where-Object { [string]$_.path -ceq 'toolchain-resolution.txt' })
        $resolvedAgp = if ($resolutionArtifact.Count -eq 1 -and (Test-Path -LiteralPath $resolutionPath -PathType Leaf) -and
            (Get-FileSha256 -Path $resolutionPath) -ceq [string]$resolutionArtifact[0].sha256) {
            Get-ResolvedAndroidGradlePluginVersion -ReportText (Get-Content -LiteralPath $resolutionPath -Raw)
        } else { $null }
        $refreshRecord = $null
        $refreshRecordPath = $null
        if ([string]$index.refresh_record_path -and [string]$index.refresh_record_digest -match '^[0-9a-fA-F]{64}$' -and
            [string]$index.refresh_record_path -notmatch '(^|[/\\])\.\.([/\\]|$)' -and -not [System.IO.Path]::IsPathRooted([string]$index.refresh_record_path)) {
            $refreshRecordPath = [System.IO.Path]::GetFullPath((Join-Path $root ([string]$index.refresh_record_path)))
            if ($refreshRecordPath.StartsWith($rootPrefix,[System.StringComparison]::OrdinalIgnoreCase) -and
                (Test-Path -LiteralPath $refreshRecordPath -PathType Leaf) -and
                (Get-FileSha256 -Path $refreshRecordPath) -ceq [string]$index.refresh_record_digest) {
                $refreshRecord = Read-SafeJson -Path $refreshRecordPath
            }
        }
        $transformedBaseline = [string]$index.provenance -ceq 'TransformedTargetComparison' -and
            [string]$baselineManifest.purpose -ceq 'Comparison' -and
            $transformCheck.IsValid -and
            [string]$index.target_commit -ceq $ExpectedTargetCommit -and
            [string]$index.target_tree -ceq [string]$baselineManifest.git.original_target_tree -and
            [string]$baselineManifest.git.original_target_commit -ceq $ExpectedTargetCommit -and
            [string]$transform.original_commit -ceq $ExpectedTargetCommit -and
            [string]$transform.tested_commit -ceq $baselineSourceCommit -and
            [string]$transform.tested_tree -ceq [string]$baselineManifest.git.source_tree -and
            [string]$index.tested_commit -ceq $baselineSourceCommit -and
            [string]$index.tested_tree -ceq [string]$baselineManifest.git.source_tree -and
            [string]$baselineManifest.git.tested_tree -ceq [string]$index.tested_tree -and
            [string]$index.transform_record_digest -ceq [string]$transform.record_sha256 -and
            [string]$baselineManifest.toolchain.android_gradle_plugin -ceq '9.5.1' -and $resolvedAgp -ceq '9.5.1' -and
            [string]$index.refresh_method -ceq 'OwnerReviewedAgp951TransformedTargetRefresh' -and
            [string]$refreshRecord.review_type -ceq 'AcceptedTargetRefresh' -and
            [string]$refreshRecord.refresh_method -ceq 'OwnerReviewedAgp951TransformedTargetRefresh' -and
            [string]$refreshRecord.target_commit -ceq $ExpectedTargetCommit -and
            [string]$refreshRecord.target_tree -ceq [string]$index.target_tree -and
            [string]$refreshRecord.tested_tree -ceq [string]$index.tested_tree -and
            [string]$refreshRecord.transform_record_digest -ceq [string]$index.transform_record_digest
        if (-not $transformedBaseline) {
        $sameTreePromotion = [string]$index.provenance -ceq 'ArchivedAcceptedRun' -and
            [string]$index.tested_commit -ceq $baselineSourceCommit -and
            [string]$index.integrated_commit -ceq $ExpectedTargetCommit -and
            [string]$index.target_commit -ceq $ExpectedTargetCommit -and
            [string]$index.run_id -ceq [string]$baselineManifest.run_id -and
            [string]$index.tested_tree -match '^[0-9a-fA-F]{40,64}$' -and
            [string]$index.target_tree -match '^[0-9a-fA-F]{40,64}$' -and
            [string]$baselineManifest.git.source_tree -ceq [string]$index.tested_tree -and
            [string]$index.tested_tree -ceq [string]$index.target_tree
        if (-not $sameTreePromotion) { throw 'Accepted baseline source commit differs from the exact candidate target without a trusted same-tree promotion binding' }
        }
    }
    if ([string]$candidateManifest.purpose -cne 'Candidate' -or [string]$candidateManifest.git.target_commit -cne $ExpectedTargetCommit) {
        throw 'Candidate bundle is not bound to the exact expected target commit'
    }
    $bundleDigest = Get-CoverageBundleDigest -BundlePath $baselineRoot
    $indexValidation = Test-AcceptedBaselineIndex -Index $index -ExpectedTargetCommit $ExpectedTargetCommit -ActualBundleDigest $bundleDigest
    if (-not $indexValidation.IsValid) { throw ($indexValidation.Errors -join '; ') }

    $changedArtifacts = @($candidateManifest.artifacts | Where-Object { [string]$_.path -ceq 'changed-paths.txt' })
    if ($changedArtifacts.Count -ne 1) { throw 'Candidate bundle must bind exactly one changed-paths.txt artifact' }
    $changedPathsPath = Join-Path $candidateRoot 'changed-paths.txt'
    if (-not (Test-Path -LiteralPath $changedPathsPath -PathType Leaf) -or
        [string]$changedArtifacts[0].sha256 -cne (Get-FileSha256 -Path $changedPathsPath)) {
        throw 'Candidate changed-paths.txt is missing or does not match its sealed artifact digest'
    }
    [PSCustomObject]@{
        comparison_bundle = $baselineRoot
        accepted_baseline_index = $indexPath
        changed_paths = $changedPathsPath
        target_commit = $ExpectedTargetCommit
        run_id = [string]$index.run_id
        bundle_digest = $bundleDigest
        provenance = [string]$index.provenance
        comparison_only = [bool]$ComparisonOnlyTransformedTarget
    } | ConvertTo-Json -Depth 6 -Compress
    exit 0
} catch {
    [Console]::Error.WriteLine("Accepted baseline resolution failed: $_")
    exit 2
}
