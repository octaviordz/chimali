param([string]$SdkRoot = 'C:\Users\octav\AppData\Local\Android\Sdk')
$ErrorActionPreference = 'Stop'
$tools = Join-Path $SdkRoot 'build-tools\36.1.0'
$app = 'release-app-0083f39d-test-signed.apk'
$test = 'release-test-0083f39d-test-signed.apk'
$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add('Independent APK inspection; 2026-12-20')
$lines.Add('Android SDK Build Tools 36.1.0')
function Run-Captured([string]$Executable, [string[]]$Arguments) {
    $lines.Add('')
    $lines.Add('Command: ' + [IO.Path]::GetFileName($Executable) + ' ' + ($Arguments -join ' '))
    $result = & $Executable @Arguments 2>&1
    $code = $LASTEXITCODE
    $lines.Add("exit=$code")
    foreach ($line in $result) { $lines.Add([string]$line) }
    if ($code -ne 0) { throw "Command failed with exit ${code}: $Executable" }
    return ,$result
}
foreach ($apk in @($app, $test)) {
    [void](Run-Captured (Join-Path $tools 'apksigner.bat') @('verify', '--print-certs', (Join-Path $PSScriptRoot $apk)))
    [void](Run-Captured (Join-Path $tools 'aapt.exe') @('dump', 'badging', (Join-Path $PSScriptRoot $apk)))
}
$tree = Run-Captured (Join-Path $tools 'aapt.exe') @('dump', 'xmltree', (Join-Path $PSScriptRoot $test), 'AndroidManifest.xml')
$lines.Add('Relevant instrumentation manifest nodes:')
foreach ($line in $tree) {
    if ([string]$line -match 'instrumentation|AndroidJUnitRunner|targetPackage') { $lines.Add([string]$line) }
}
$dest = Join-Path $PSScriptRoot 'apk-independent-inspection-20261220.txt'
Set-Content -LiteralPath $dest -Value $lines -Encoding utf8
Write-Output "Wrote $dest"


