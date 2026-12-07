Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
$gradle = Join-Path $repoRoot "gradlew.bat"
$debugKeystore = Join-Path $env:USERPROFILE ".android/debug.keystore"
$testKeyDirectory = Join-Path $repoRoot "build/security-tests"
$testKeystore = Join-Path $testKeyDirectory "release-signing-policy-test.keystore"
$testStorePassword = "synthetic-store-password"
$testKeyPassword = "synthetic-key-password"
$testKeyAlias = "chimali-test-only"
$names = @(
    "CHIMALI_RELEASE_STORE_FILE",
    "CHIMALI_RELEASE_STORE_PASSWORD",
    "CHIMALI_RELEASE_KEY_ALIAS",
    "CHIMALI_RELEASE_KEY_PASSWORD"
)
$previous = @{}
foreach ($name in $names) {
    $previous[$name] = [Environment]::GetEnvironmentVariable($name, "Process")
}

function Invoke-GradlePolicyCheck {
    param([string[]]$Arguments)

    $output = & $gradle @Arguments --no-daemon --no-configuration-cache --offline --console=plain 2>&1
    $exitCode = $LASTEXITCODE
    [pscustomobject]@{
        ExitCode = $exitCode
        Text = ($output | Out-String)
    }
}

try {
    foreach ($name in $names) {
        [Environment]::SetEnvironmentVariable($name, $null, "Process")
    }

    $unconfiguredReport = Invoke-GradlePolicyCheck -Arguments @(":app:signingReport")
    if ($unconfiguredReport.ExitCode -ne 0 -or $unconfiguredReport.Text -notmatch "Variant: release\s+Config: none") {
        throw "The unconfigured release variant did not remain unsigned."
    }

    $missing = Invoke-GradlePolicyCheck -Arguments @(":app:assembleRelease")
    if ($missing.ExitCode -eq 0 -or $missing.Text -notmatch "Release packaging is blocked") {
        throw "Release packaging did not fail closed when no production signing identity was configured."
    }

    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_STORE_FILE", (Join-Path $env:TEMP "chimali-partial-signing.keystore"), "Process")
    $partial = Invoke-GradlePolicyCheck -Arguments @(":app:tasks")
    if ($partial.ExitCode -eq 0 -or $partial.Text -notmatch "Production release signing is partially configured") {
        throw "Partial production signing configuration was not rejected."
    }

    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_STORE_PASSWORD", $testStorePassword, "Process")
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_KEY_ALIAS", $testKeyAlias, "Process")
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_KEY_PASSWORD", $testKeyPassword, "Process")
    [Environment]::SetEnvironmentVariable(
        "CHIMALI_RELEASE_STORE_FILE",
        (Join-Path $env:TEMP "chimali-missing-signing-test.keystore"),
        "Process"
    )
    $missingKeystore = Invoke-GradlePolicyCheck -Arguments @(":app:validateProductionReleaseSigning")
    if ($missingKeystore.ExitCode -eq 0 -or $missingKeystore.Text -notmatch "keystore file is unavailable") {
        throw "A configured but unavailable production keystore was not rejected."
    }

    if (-not (Test-Path -LiteralPath $debugKeystore -PathType Leaf)) {
        throw "The Android debug keystore required for the synthetic rejection case is unavailable."
    }
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_STORE_FILE", $debugKeystore, "Process")
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_STORE_PASSWORD", "android", "Process")
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_KEY_ALIAS", "androiddebugkey", "Process")
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_KEY_PASSWORD", "android", "Process")
    $debugKeystoreRejected = Invoke-GradlePolicyCheck -Arguments @(":app:validateProductionReleaseSigning")
    if ($debugKeystoreRejected.ExitCode -eq 0 -or $debugKeystoreRejected.Text -notmatch "public Android debug keystore cannot sign") {
        throw "The public Android debug keystore was accepted as a product release identity."
    }

    $javaPath = (Get-Command java -ErrorAction Stop).Source
    $keytool = Join-Path (Split-Path -Parent $javaPath) "keytool.exe"
    if (-not (Test-Path -LiteralPath $keytool -PathType Leaf)) {
        throw "The configured Java toolchain does not contain keytool for the synthetic signing test."
    }
    New-Item -ItemType Directory -Path $testKeyDirectory -Force | Out-Null
    $keytoolOutput = & $keytool -genkeypair -noprompt -keystore $testKeystore -storepass $testStorePassword `
        -keypass $testKeyPassword -alias $testKeyAlias -dname "CN=Chimali Signing Policy Test" `
        -keyalg RSA -keysize 2048 -validity 30 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Could not create the disposable test keystore. $($keytoolOutput | Out-String)"
    }
    [Environment]::SetEnvironmentVariable("CHIMALI_RELEASE_STORE_FILE", $testKeystore, "Process")

    $configured = Invoke-GradlePolicyCheck -Arguments @(
        ":app:validateProductionReleaseSigning",
        ":app:signingReport"
    )
    if ($configured.ExitCode -ne 0) {
        throw "A complete synthetic signing configuration did not pass the release-signing gate. $($configured.Text)"
    }
    if ($configured.Text -notmatch "Variant: release\s+Config: productionRelease") {
        throw "The release variant did not resolve to the explicitly configured production signing identity."
    }
    if ($configured.Text -notmatch "Variant: diagnosticRelease\s+Config: devRelease") {
        throw "The isolated diagnosticRelease variant no longer uses its separate development signing identity."
    }

    Write-Output "PASS: release remains unsigned and packaging fails closed without production signing; partial configuration, missing keystore, and the public debug keystore are rejected; a disposable test key selects productionRelease while diagnosticRelease remains devRelease-signed."
}
finally {
    foreach ($name in $names) {
        [Environment]::SetEnvironmentVariable($name, $previous[$name], "Process")
    }
    if (Test-Path -LiteralPath $testKeystore -PathType Leaf) {
        Remove-Item -LiteralPath $testKeystore -Force
    }
}
