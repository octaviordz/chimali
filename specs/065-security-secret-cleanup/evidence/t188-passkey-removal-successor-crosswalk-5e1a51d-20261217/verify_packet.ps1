param(
    [Parameter(Mandatory = $true)][string]$Repository,
    [string]$PacketDirectory = $PSScriptRoot
)
$ErrorActionPreference = 'Stop'
$Repository = (Resolve-Path -LiteralPath $Repository).Path
$PacketDirectory = (Resolve-Path -LiteralPath $PacketDirectory).Path
$failed = [System.Collections.Generic.List[string]]::new()

foreach ($line in Get-Content -LiteralPath (Join-Path $PacketDirectory 'SHA256SUMS.txt')) {
    if ($line -notmatch '^([0-9a-f]{64})\s+(.+)$') { $failed.Add("Malformed manifest line: $line"); continue }
    $expected = $Matches[1]
    $path = Join-Path $PacketDirectory $Matches[2]
    if (!(Test-Path -LiteralPath $path -PathType Leaf)) { $failed.Add("Missing packet file: $path"); continue }
    $actual = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { $failed.Add("Packet hash mismatch: $path") }
}

$candidate = '5e1a51dcc3f596cfb893f6177d5b914079ed129f'
$tree = '74bd66f8195204095968b0484127be29b6643e24'
$actualTree = (& git -C $Repository rev-parse "$candidate^{tree}").Trim()
if ($actualTree -ne $tree) { $failed.Add("Candidate tree mismatch: $actualTree") }

foreach ($row in Import-Csv (Join-Path $PacketDirectory 'candidate-source-bindings.csv')) {
    $blob = (& git -C $Repository rev-parse "$candidate`:$($row.path)").Trim()
    if ($blob -ne $row.git_blob) { $failed.Add("Git blob mismatch: $($row.path)") }
}

foreach ($row in Import-Csv (Join-Path $PacketDirectory 'evidence-reports.csv')) {
    $report = Join-Path $Repository $row.repository_relative_report.Trim()
    if (!(Test-Path -LiteralPath $report -PathType Leaf)) { $failed.Add("Missing retained report: $report"); continue }
    try { [xml]$xml = Get-Content -LiteralPath $report -Raw }
    catch { $failed.Add("Invalid JUnit XML: $report"); continue }
    $suite = $xml.testsuite
    if (!$suite) { $failed.Add("Missing testsuite root: $report"); continue }
    if ($suite.failures -ne '0' -or $suite.errors -ne '0') { $failed.Add("Reported test failure/error: $report") }
}

if ($failed.Count) { $failed | ForEach-Object { Write-Error $_ }; exit 1 }
Write-Output 'PASS: packet hashes, candidate tree, source Git blobs, retained report paths/XML, and zero failure/error counts verified.'
