param(
    [string]$DebugManifestPath = (Join-Path $PSScriptRoot "../../app/build/intermediates/merged_manifest/debug/processDebugMainManifest/AndroidManifest.xml"),
    [string]$ReleaseManifestPath = (Join-Path $PSScriptRoot "../../app/build/intermediates/merged_manifest/release/processReleaseMainManifest/AndroidManifest.xml"),
    [string]$BackupRulesPath = (Join-Path $PSScriptRoot "../../app/src/main/res/xml/backup_rules.xml"),
    [string]$DataExtractionRulesPath = (Join-Path $PSScriptRoot "../../app/src/main/res/xml/data_extraction_rules.xml")
)

$ErrorActionPreference = "Stop"
$CameraPermission = "android.permission.CAMERA"
$AndroidNamespace = "http://schemas.android.com/apk/res/android"
$RequiredBackupDomains = @(
    "root",
    "file",
    "database",
    "sharedpref",
    "external",
    "device_root",
    "device_file",
    "device_database",
    "device_sharedpref"
)

function Read-XmlDocument([string]$Path, [string]$Description) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "$Description not found: $Path"
    }

    $document = [System.Xml.XmlDocument]::new()
    $document.XmlResolver = $null
    $document.Load((Resolve-Path -LiteralPath $Path).Path)
    return $document
}

function Read-ManifestPolicy([string]$ManifestPath) {
    $document = Read-XmlDocument $ManifestPath "Merged manifest"
    if ($document.DocumentElement.LocalName -ne "manifest") {
        throw "Invalid Android manifest root element: $ManifestPath"
    }

    $namespace = [System.Xml.XmlNamespaceManager]::new($document.NameTable)
    $namespace.AddNamespace("android", $AndroidNamespace)
    $application = $document.SelectSingleNode("/manifest/application", $namespace)
    if ($null -eq $application) {
        throw "Merged manifest has no application element: $ManifestPath"
    }

    $hasCameraPermission = $false
    $permissions = $document.SelectNodes("/manifest/uses-permission | /manifest/uses-permission-sdk-23", $namespace)
    foreach ($permission in $permissions) {
        if ($permission.GetAttribute("name", $AndroidNamespace) -eq $CameraPermission) {
            $hasCameraPermission = $true
            break
        }
    }

    return [pscustomobject]@{
        CameraPermission = $hasCameraPermission
        AllowBackup = $application.GetAttribute("allowBackup", $AndroidNamespace)
        FullBackupContent = $application.GetAttribute("fullBackupContent", $AndroidNamespace)
        DataExtractionRules = $application.GetAttribute("dataExtractionRules", $AndroidNamespace)
    }
}

function Assert-ExcludedDomains([System.Xml.XmlNode]$Parent, [string[]]$Domains, [string]$Description) {
    $exclusions = @{}
    foreach ($exclude in $Parent.SelectNodes("./exclude")) {
        $domain = $exclude.GetAttribute("domain")
        $path = $exclude.GetAttribute("path")
        if (-not [string]::IsNullOrWhiteSpace($domain) -and $path -eq ".") {
            $exclusions[$domain] = $true
        }
    }

    $missing = @($Domains | Where-Object { -not $exclusions.ContainsKey($_) })
    if ($missing.Count -gt 0) {
        throw "$Description must exclude path '.' for domains: $($missing -join ', ')"
    }

    if ($Parent.SelectNodes(".//include").Count -gt 0) {
        throw "$Description must not include app data while local secrets are excluded from backup."
    }
}

function Assert-BackupPolicy([string]$BackupPath, [string]$DataExtractionPath) {
    $legacy = Read-XmlDocument $BackupPath "Legacy backup rules"
    if ($legacy.DocumentElement.LocalName -ne "full-backup-content") {
        throw "Legacy backup rules must use a full-backup-content root: $BackupPath"
    }
    Assert-ExcludedDomains $legacy.DocumentElement $RequiredBackupDomains "Legacy backup rules"

    $modern = Read-XmlDocument $DataExtractionPath "Android 12+ data-extraction rules"
    if ($modern.DocumentElement.LocalName -ne "data-extraction-rules") {
        throw "Data-extraction rules must use a data-extraction-rules root: $DataExtractionPath"
    }

    foreach ($mode in @("cloud-backup", "device-transfer")) {
        $section = $modern.DocumentElement.SelectSingleNode("./$mode")
        if ($null -eq $section) {
            throw "Android 12+ data-extraction rules must define $mode exclusions."
        }
        Assert-ExcludedDomains $section $RequiredBackupDomains "Android 12+ $mode rules"
    }

    foreach ($section in $modern.DocumentElement.SelectNodes("./cross-platform-transfer")) {
        if ($section.GetAttribute("platform") -ne "ios") {
            throw "Android cross-platform transfer must declare the supported ios platform."
        }

        $parameters = $section.SelectSingleNode("./platform-specific-params")
        if ($null -eq $parameters) {
            throw "Android cross-platform transfer must include platform-specific-params."
        }
        foreach ($attribute in @("bundleId", "teamId", "contentVersion")) {
            if ([string]::IsNullOrWhiteSpace($parameters.GetAttribute($attribute))) {
                throw "Android cross-platform transfer requires a non-empty $attribute."
            }
        }

        Assert-ExcludedDomains $section $RequiredBackupDomains "Android cross-platform transfer rules"
    }
}

try {
    $debug = Read-ManifestPolicy $DebugManifestPath
    $release = Read-ManifestPolicy $ReleaseManifestPath

    if (-not $debug.CameraPermission) {
        throw "Debug merged manifest must declare $CameraPermission for the debug-only development QR scanner."
    }
    if ($release.CameraPermission) {
        throw "Release merged manifest must not declare $CameraPermission."
    }

    foreach ($variant in @(@("debug", $debug), @("release", $release))) {
        $name = $variant[0]
        $policy = $variant[1]
        if ($policy.AllowBackup -ne "false") {
            throw "$name merged manifest must explicitly set android:allowBackup='false'."
        }
        if ($policy.FullBackupContent -ne "@xml/backup_rules") {
            throw "$name merged manifest must reference @xml/backup_rules for pre-Android 12 backup policy."
        }
        if ($policy.DataExtractionRules -ne "@xml/data_extraction_rules") {
            throw "$name merged manifest must reference @xml/data_extraction_rules for Android 12+ backup policy."
        }
    }

    Assert-BackupPolicy $BackupRulesPath $DataExtractionRulesPath
    Write-Host "PASS: debug-only CAMERA boundary and disabled backup policy are present in both merged variants; legacy, cloud, and device-transfer rules exclude app data."
    exit 0
} catch {
    Write-Error $_
    exit 1
}
