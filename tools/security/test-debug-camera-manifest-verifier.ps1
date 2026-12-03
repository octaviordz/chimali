$ErrorActionPreference = "Stop"
$verifier = Join-Path $PSScriptRoot "verify-debug-camera-manifest.ps1"
$powershell = (Get-Process -Id $PID).Path
$fixtureRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("chimali-manifest-policy-" + [guid]::NewGuid().ToString("N"))
$tempRootFullPath = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd([System.IO.Path]::DirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
$fixtureRootFullPath = [System.IO.Path]::GetFullPath($fixtureRoot)
if (-not $fixtureRootFullPath.StartsWith($tempRootFullPath, [System.StringComparison]::OrdinalIgnoreCase) -or
    -not ([System.IO.Path]::GetFileName($fixtureRootFullPath).StartsWith("chimali-manifest-policy-", [System.StringComparison]::Ordinal))) {
    throw "Refusing to use a manifest fixture directory outside the generated temporary test path."
}
New-Item -ItemType Directory -Path $fixtureRoot | Out-Null

$debugPath = Join-Path $fixtureRoot "debug.xml"
$releasePath = Join-Path $fixtureRoot "release.xml"
$backupPath = Join-Path $fixtureRoot "backup_rules.xml"
$extractionPath = Join-Path $fixtureRoot "data_extraction_rules.xml"
$domains = @("root", "file", "database", "sharedpref", "external", "device_root", "device_file", "device_database", "device_sharedpref")
$exclusions = ($domains | ForEach-Object { "    <exclude domain=`"$_`" path=`".`" />" }) -join "`n"

function Write-Manifest([string]$Path, [bool]$HasCamera, [string]$AllowBackup = "false", [string]$LegacyRef = "@xml/backup_rules", [string]$ModernRef = "@xml/data_extraction_rules") {
    $permission = if ($HasCamera) { '<uses-permission android:name="android.permission.CAMERA" />' } else { "" }
    $xml = @"
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">$permission<application android:allowBackup="$AllowBackup" android:fullBackupContent="$LegacyRef" android:dataExtractionRules="$ModernRef" /></manifest>
"@
    [System.IO.File]::WriteAllText($Path, $xml, [System.Text.UTF8Encoding]::new($false))
}

function Write-ValidBackupRules {
    $legacy = "<?xml version=`"1.0`" encoding=`"utf-8`"?><full-backup-content>`n$exclusions`n</full-backup-content>"
    $modern = @"
<?xml version="1.0" encoding="utf-8"?>
<data-extraction-rules>
  <cloud-backup>
$exclusions
  </cloud-backup>
  <device-transfer>
$exclusions
  </device-transfer>
</data-extraction-rules>
"@
    [System.IO.File]::WriteAllText($backupPath, $legacy, [System.Text.UTF8Encoding]::new($false))
    [System.IO.File]::WriteAllText($extractionPath, $modern, [System.Text.UTF8Encoding]::new($false))
}

function Add-CrossPlatformSection([string]$SectionXml) {
    $modern = [System.IO.File]::ReadAllText($extractionPath).Replace("</data-extraction-rules>", "$SectionXml`n</data-extraction-rules>")
    [System.IO.File]::WriteAllText($extractionPath, $modern, [System.Text.UTF8Encoding]::new($false))
}

function Reset-ValidFixtures {
    Write-Manifest $debugPath $true
    Write-Manifest $releasePath $false
    Write-ValidBackupRules
}

function Invoke-ManifestVerifier {
    & $powershell -NoProfile -File $verifier `
        -DebugManifestPath $debugPath `
        -ReleaseManifestPath $releasePath `
        -BackupRulesPath $backupPath `
        -DataExtractionRulesPath $extractionPath *> $null
    return $LASTEXITCODE
}

function Assert-Rejected([string]$Description) {
    if ((Invoke-ManifestVerifier) -eq 0) {
        throw "Verifier accepted invalid policy: $Description"
    }
}

try {
    Reset-ValidFixtures
    if ((Invoke-ManifestVerifier) -ne 0) {
        throw "Verifier rejected the intended debug/release camera and backup policies."
    }

    Reset-ValidFixtures
    $crossPlatformPolicy = @"
  <cross-platform-transfer platform="ios">
$exclusions
    <platform-specific-params bundleId="com.example.ios" teamId="ABCDE12345" contentVersion="1" />
  </cross-platform-transfer>
"@
    Add-CrossPlatformSection $crossPlatformPolicy
    if ((Invoke-ManifestVerifier) -ne 0) {
        throw "Verifier rejected a cross-platform transfer section with complete exclusions and required identifiers."
    }

    Reset-ValidFixtures
    Write-Manifest $debugPath $false
    Assert-Rejected "debug camera permission omitted"

    Reset-ValidFixtures
    Write-Manifest $releasePath $true
    Assert-Rejected "release camera permission leaked"

    Reset-ValidFixtures
    Write-Manifest $debugPath $true "true"
    Assert-Rejected "debug backup enabled"

    Reset-ValidFixtures
    Write-Manifest $releasePath $false "true"
    Assert-Rejected "release backup enabled"

    Reset-ValidFixtures
    Write-Manifest $debugPath $true "false" ""
    Assert-Rejected "debug legacy backup rules reference missing"

    Reset-ValidFixtures
    Write-Manifest $releasePath $false "false" "@xml/backup_rules" ""
    Assert-Rejected "release modern data-extraction rules reference missing"

    Reset-ValidFixtures
    $legacyWithoutDatabase = [System.IO.File]::ReadAllText($backupPath).Replace('<exclude domain="database" path="." />', "")
    [System.IO.File]::WriteAllText($backupPath, $legacyWithoutDatabase, [System.Text.UTF8Encoding]::new($false))
    Assert-Rejected "legacy rules omit database state"

    Reset-ValidFixtures
    $cloudWithoutDatabase = [System.IO.File]::ReadAllText($extractionPath).Replace('<exclude domain="database" path="." />', "")
    [System.IO.File]::WriteAllText($extractionPath, $cloudWithoutDatabase, [System.Text.UTF8Encoding]::new($false))
    Assert-Rejected "cloud backup rules omit database state"

    Reset-ValidFixtures
    $transferWithoutDatabase = [regex]::Replace(
        [System.IO.File]::ReadAllText($extractionPath),
        '(?s)(<device-transfer>.*?)<exclude domain="database" path="\." />',
        '$1',
        1
    )
    [System.IO.File]::WriteAllText($extractionPath, $transferWithoutDatabase, [System.Text.UTF8Encoding]::new($false))
    Assert-Rejected "device-transfer rules omit database state"

    Reset-ValidFixtures
    $modernWithoutTransfer = [System.IO.File]::ReadAllText($extractionPath) -replace '(?s)  <device-transfer>.*?</device-transfer>', ""
    [System.IO.File]::WriteAllText($extractionPath, $modernWithoutTransfer, [System.Text.UTF8Encoding]::new($false))
    Assert-Rejected "device-transfer section missing"

    Reset-ValidFixtures
    $legacyWithInclude = [System.IO.File]::ReadAllText($backupPath).Replace("<full-backup-content>", '<full-backup-content><include domain="file" path="." />')
    [System.IO.File]::WriteAllText($backupPath, $legacyWithInclude, [System.Text.UTF8Encoding]::new($false))
    Assert-Rejected "legacy rules include app data"

    Reset-ValidFixtures
    Add-CrossPlatformSection '<cross-platform-transfer platform="ios"><platform-specific-params bundleId="com.example.ios" teamId="ABCDE12345" contentVersion="1" /></cross-platform-transfer>'
    Assert-Rejected "cross-platform transfer omits app-data exclusions"

    Reset-ValidFixtures
    Add-CrossPlatformSection "<cross-platform-transfer platform=`"ios`">$exclusions</cross-platform-transfer>"
    Assert-Rejected "cross-platform transfer omits required platform identifiers"

    Reset-ValidFixtures
    $crossPlatformWithInclude = @"
<cross-platform-transfer platform="ios">
$exclusions
    <include domain="file" path="." />
    <platform-specific-params bundleId="com.example.ios" teamId="ABCDE12345" contentVersion="1" />
</cross-platform-transfer>
"@
    Add-CrossPlatformSection $crossPlatformWithInclude
    Assert-Rejected "cross-platform transfer includes app data"

    Reset-ValidFixtures
    Add-CrossPlatformSection "<cross-platform-transfer platform=`"android`">$exclusions<platform-specific-params bundleId=`"com.example.ios`" teamId=`"ABCDE12345`" contentVersion=`"1`" /></cross-platform-transfer>"
    Assert-Rejected "cross-platform transfer declares an unsupported platform"

    Reset-ValidFixtures
    [System.IO.File]::WriteAllText($releasePath, "<manifest", [System.Text.UTF8Encoding]::new($false))
    Assert-Rejected "malformed merged manifest XML"

    Write-Host "PASS: valid legacy/cloud/device/cross-platform policies accepted; 16 negative manifest and backup-rule fixtures rejected."
} finally {
    if ($fixtureRootFullPath.StartsWith($tempRootFullPath, [System.StringComparison]::OrdinalIgnoreCase) -and
        [System.IO.Path]::GetFileName($fixtureRootFullPath).StartsWith("chimali-manifest-policy-", [System.StringComparison]::Ordinal)) {
        Remove-Item -LiteralPath $fixtureRootFullPath -Recurse -Force -ErrorAction SilentlyContinue
    }
}

exit 0
