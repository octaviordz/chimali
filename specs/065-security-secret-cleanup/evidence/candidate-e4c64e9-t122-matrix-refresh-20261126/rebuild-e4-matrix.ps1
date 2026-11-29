[CmdletBinding()]
param([Parameter(Mandatory = $true)][string]$FeatureRoot)

$ErrorActionPreference = 'Stop'
$FeatureRoot = [IO.Path]::GetFullPath($FeatureRoot)
$evidence = Join-Path $FeatureRoot 'evidence'
$source = Join-Path $evidence 't122-independent-review-matrix-candidate-3b349c-20261124.md'
$destination = Join-Path $evidence 't122-independent-review-matrix-candidate-e4c64e9-20261126.md'
$lines = Get-Content -LiteralPath $source
$tableIndex = -1
for ($index = 0; $index -lt $lines.Count; $index++) {
    if ($lines[$index] -like '| # | Candidate source*') { $tableIndex = $index; break }
}
if ($tableIndex -lt 0) { throw 'Could not locate the 56-row source matrix.' }

$table = [Collections.Generic.List[string]]::new()
$rowCount = 0
for ($index = $tableIndex; $index -lt $lines.Count; $index++) {
    $line = $lines[$index]
    if ($line -match '^\|\s*\d+\s*\|') {
        $cells = $line.Split('|')
        if ($cells.Count -ne 9) { throw "Unexpected matrix column count on row $($cells[1])." }
        $number = [int]$cells[1].Trim()
        switch ($number) {
            8 {
                $cells[5] = ' Accept with limitation '
                $cells[6] = 'Both direct Log.println sites now require isDebug. The reviewer accepts this release-output gate with limits: the host observation of !isDebug comes from the pre-refresh run; the exact e4 capture XML records 2/2 passed but does not identify the conditional branch; the true branch and production-signed destination remain unverified.'
                $cells[7] = 'Independent e4 review and artifact-scope note: [candidate review](t122-independent-review-refresh-candidate-e4c64e9-20261126.md); [candidate coverage](t123-coverage-candidate-e4c64e9-20261126.md); [pre-refresh host report](t122-baseline-measurements-debug-gate-candidate-35ce3b-pre-refresh-20261126/t122-baseline-measurements-debug-gate-candidate-35ce3b-pre-refresh-20261126.md).'
            }
            17 {
                $cells[5] = ' Accept with limitation '
                $cells[6] = 'Candidate 35ce review corrected the getProfileProxy(false) retry path and converted stale unregister SecurityException into a fixed typed permission failure; row 38 propagation was also accepted. The independent reviewer carried these dispositions to e4 because the production emitter source is unchanged. Host evidence does not establish live HID behavior, production signing, or production destinations.'
                $cells[7] = 'Carry-forward and rationale: [candidate 35ce review](t122-independent-review-refresh-candidate-35ce3b-20261126.md); [candidate e4 disposition](t122-independent-review-refresh-candidate-e4c64e9-20261126.md).'
            }
            38 {
                $cells[5] = ' Accept with limitation '
                $cells[6] = 'Candidate 35ce review accepted the existing transport handling after row 17 began returning a typed Bluetooth permission failure instead of allowing SecurityException to escape. The transport source is unchanged and the reviewer carried the disposition to e4. Live HID interaction, production signing, and runtime destinations remain unverified.'
                $cells[7] = 'Carry-forward and rationale: [candidate 35ce review](t122-independent-review-refresh-candidate-35ce3b-20261126.md); [candidate e4 disposition](t122-independent-review-refresh-candidate-e4c64e9-20261126.md).'
            }
            56 {
                $cells[2] = 'Removed from candidate: `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt`'
                $cells[5] = ' Accept with limitation '
                $cells[6] = 'The e4 candidate removes the obsolete :core:bluetooth module and app binding; source search found no remaining references, while active :feature:fido2 HID remains. The reviewer accepts removal with limits: wiring coverage is API 35 AOSP only, and live HID plus production signing/runtime behavior remain unverified.'
                $cells[7] = 'Independent e4 review: [candidate review](t122-independent-review-refresh-candidate-e4c64e9-20261126.md); prior scoped evidence: [owner removal note](t122-row56-hid-removal-working-tree-20261126.md).'
            }
        }
        $table.Add(('|' + ($cells[1..7] -join '|') + '|'))
        $rowCount++
    } elseif ($rowCount -gt 0) {
        break
    } else {
        $table.Add($line)
    }
}
if ($rowCount -ne 56) { throw "Expected 56 register rows; found $rowCount." }

$header = @'
# T122 independent-review response matrix — candidate e4c64e9

This candidate-bound matrix carries forward the 54 unchanged dispositions from candidate 35ce and records the renewed row 8 and row 56 dispositions. Candidate-specific evidence scope and the full reviewer rationale are in `t122-independent-review-refresh-candidate-e4c64e9-20261126.md`.

**Reviewer:** Independent security reviewer (Antigravity agent, session `82c37858`)  
**Role:** Independent semantic reviewer — not implementer, policy acceptor, or production signing authority  
**Date:** 2026-11-26  
**Candidate:** `e4c64e947bc9d06740c30068d764570d536a2a39`; tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`  
**Outcome:** 2 Accept, 54 Accept with limitation, 0 Needs correction, 0 Unable to conclude. This is not overall T122 or feature acceptance.

The carry-forward dispositions are from the independent candidate-35ce review. The row 8 and row 56 dispositions are from the independent candidate-e4 review. Older evidence links retained in unchanged rows remain scoped to their original candidate and are not represented as e4 reruns.

'@
[IO.File]::WriteAllText($destination, $header + ($table -join "`n") + "`n", [Text.UTF8Encoding]::new($false))
"Rows=$rowCount"
"Matrix SHA-256=$((Get-FileHash -LiteralPath $destination -Algorithm SHA256).Hash)"
