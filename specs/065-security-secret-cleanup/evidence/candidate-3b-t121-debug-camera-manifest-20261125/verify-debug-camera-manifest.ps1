[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$CandidateRoot)
$ErrorActionPreference = 'Stop'
$CandidateRoot = [IO.Path]::GetFullPath($CandidateRoot)
$expectedCommit = '3b349c903db7fa495133d29e71d9ebc802980ef0'
$expectedTree = 'ea09d615a0386bf9ac4aef64b3356173d00e0774'
$head = (& git -C $CandidateRoot rev-parse HEAD).Trim()
$tree = (& git -C $CandidateRoot rev-parse 'HEAD^{tree}').Trim()
if ($head -cne $expectedCommit -or $tree -cne $expectedTree) { throw "Candidate identity mismatch: $head / $tree" }
function Read-CameraManifest([string]$Path) {
    [xml]$xml = Get-Content -LiteralPath $Path -Raw
    $manager = [Xml.XmlNamespaceManager]::new($xml.NameTable)
    $manager.AddNamespace('android', 'http://schemas.android.com/apk/res/android')
    $permission = $null -ne $xml.SelectSingleNode('/manifest/uses-permission[@android:name="android.permission.CAMERA"]', $manager)
    $feature = $xml.SelectSingleNode('/manifest/uses-feature[@android:name="android.hardware.camera"]', $manager)
    $required = if ($feature) { $feature.GetAttribute('required', 'http://schemas.android.com/apk/res/android') } else { 'absent' }
    return [pscustomobject]@{ Permission=$permission; Feature=($null -ne $feature); Required=$required; Hash=(Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash }
}
$debugPath = Join-Path $CandidateRoot 'app/build/intermediates/merged_manifest/debug/processDebugMainManifest/AndroidManifest.xml'
$releasePath = Join-Path $CandidateRoot 'app/build/intermediates/merged_manifest/release/processReleaseMainManifest/AndroidManifest.xml'
$debug = Read-CameraManifest $debugPath
$release = Read-CameraManifest $releasePath
if (-not $debug.Permission -or -not $debug.Feature -or $debug.Required -cne 'false') { throw 'Debug merged manifest did not contain CAMERA permission and optional camera feature.' }
if ($release.Permission -or $release.Feature) { throw 'Release merged manifest unexpectedly contains CAMERA permission or camera feature.' }
$sourcePath = Join-Path $CandidateRoot 'app/src/debug/AndroidManifest.xml'
"Candidate=$head tree=$tree"
"Command=./gradlew.bat :app:processReleaseMainManifest :app:processDebugMainManifest --no-daemon --console=plain"
"Debug: camera_permission=$($debug.Permission) camera_feature=$($debug.Feature) required=$($debug.Required) sha256=$($debug.Hash)"
"Release: camera_permission=$($release.Permission) camera_feature=$($release.Feature) sha256=$($release.Hash)"
"Source app/src/debug/AndroidManifest.xml sha256=$((Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash)"
