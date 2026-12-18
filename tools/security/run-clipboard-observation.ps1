[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$Serial,
    [Parameter(Mandatory)][ValidatePattern('^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)+$')][string]$TargetPackage,
    [Parameter(Mandatory)][ValidatePattern('^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)+$')][string]$TestPackage,
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$ObserverActivity,
    [Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9_-]{1,64}$')][string]$RunId,
    [Parameter(Mandatory)][ValidateSet('process-death', 'process-termination', 'scheduled-attempt', 'app-switch', 'locked-sleep', 'clipboard-replaced', 'manual-clear', 'repeat-copy', 'copy-rejected')][string]$Case,
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$OutputDirectory,
    [string]$SyntheticInputPath,
    [ValidateRange(0, 120)][int]$ManualUnlockTimeoutSeconds = 0,
    [switch]$WaitPastScheduledDeadline,
    [switch]$RequireEmptyClipboardPreflight
)

. (Join-Path $PSScriptRoot 'clipboard-observation-classification.ps1')
Assert-ClipboardObservationClassificationCases
Assert-ClipboardObservationTimingCases

$syntheticScenario = if ($SyntheticInputPath) { Get-Content -LiteralPath $SyntheticInputPath -Raw | ConvertFrom-Json -AsHashtable -ErrorAction Stop } else { $null }
if ($WaitPastScheduledDeadline -and $Case -notin @('process-death', 'process-termination')) {
    throw 'WaitPastScheduledDeadline is valid only for process-death or process-termination cases.'
}
if ($RequireEmptyClipboardPreflight -and ($Case -notin @('process-death', 'process-termination') -or -not $WaitPastScheduledDeadline)) {
    throw 'RequireEmptyClipboardPreflight is reserved for post-deadline process-death or process-termination cases.'
}
$executionMode = Get-ClipboardExecutionMode -SyntheticInput ($null -ne $syntheticScenario)
$deviceKind = if ($null -ne $syntheticScenario) { 'simulated' } else { 'unknown' }

$ErrorActionPreference = 'Stop'
$adbPath = if ($null -eq $syntheticScenario) { (Get-Command adb -ErrorAction Stop).Source } else { $null }
[void](New-Item -ItemType Directory -Path $OutputDirectory -Force)
$targetTokenFile = 'clipboard-target.expected'
$targetRepeatTokenFile = 'clipboard-target.expected.repeat'
$targetUnconfirmedTokenFile = 'clipboard-target.expected.unconfirmed'
$targetRejectTokenFile = 'clipboard-target.expected.reject'
$observerTokenFile = 'clipboard-observer.expected'
$readyFile = "clipboard-target-ready-$RunId.json"
$readyFileRepeat = "clipboard-target-ready-$RunId-repeat.json"
$readyFileUnconfirmed = "clipboard-target-ready-$RunId-unconfirmed.json"
$readyFileReject = "clipboard-target-ready-$RunId-reject.json"
$outcomeFile = "clipboard-target-outcome-$RunId.json"
$outcomeFileRepeat = "clipboard-target-outcome-$RunId-repeat.json"
$outcomeFileUnconfirmed = "clipboard-target-outcome-$RunId-unconfirmed.json"
$outcomeFileReject = "clipboard-target-outcome-$RunId-reject.json"
$observerResultFile = "clipboard-observer-result-$RunId.json"
$targetReady = $null
$targetReadyJson = $null
$targetReadyRepeat = $null
$targetReadyUnconfirmed = $null
$targetReadyReject = $null
$targetOutcome = $null
$supersededOutcome = $null
$repeatPredecessorValidated = $true
$predecessorDisposition = $null
$expectedTokenRepeat = $null
$expectedTokenUnconfirmed = $null
$expectedTokenReject = $null
$attemptOutcomeObserved = $false
$controlMatch = $null
$controlMismatch = $null
$observation = $null
$testCleanup = $null
$syntheticMarkerCleanupStatus = 'not-needed'
$targetPidBefore = $null
$observerPid = $null
$failureCode = $null
$behaviorFailure = $false
$timingVerification = 'unavailable'
$script:activeStage = 'device-preflight'
$cleanupSucceeded = $true
$targetWasStopped = $false
$targetWasKilled = $false
$targetKillRequested = $false
$targetBackgroundConfirmed = $false
$replacementInjected = $false
$controlMismatchToken = 'deliberately-different-observer-control'
$deviceSlept = $false
$sleptDuringDeadline = $false
$secureKeyguardObservedAfterWake = $false
$manualUnlockObserved = $false
$scheduledDeadlineObserved = $false
$emptyClipboardPreflight = $null
$preflightObserverRecordConsumed = $false

if ($TargetPackage -eq $TestPackage) { throw 'Target and observer must be separate packages.' }
if ($ObserverActivity -notmatch '^com\.chimali\.security\.ClipboardObserverActivity$') {
    throw 'Observer activity must be the declared test-APK clipboard observer.'
}
if ($RunId.StartsWith('control-')) { throw 'Run ID uses a reserved observer-control prefix.' }

function Invoke-AdbProcess {
    param([string[]]$Arguments, [AllowNull()][string]$StandardInputText = $null)
    if ($null -ne $syntheticScenario) {
        $stdout = if ($Arguments -contains 'get-state') { 'device' } elseif ($Arguments -contains 'path') { 'package:synthetic' } else { 'Status: ok' }
        return [pscustomobject]@{ ExitCode=0; StdOut=$stdout; StdErr='' }
    }
    $startInfo = [Diagnostics.ProcessStartInfo]::new()
    $startInfo.FileName = $adbPath
    $startInfo.UseShellExecute = $false
    $startInfo.RedirectStandardOutput = $true
    $startInfo.RedirectStandardError = $true
    $startInfo.RedirectStandardInput = $null -ne $StandardInputText
    foreach ($argument in $Arguments) { [void]$startInfo.ArgumentList.Add($argument) }
    $process = [Diagnostics.Process]::new()
    $process.StartInfo = $startInfo
    [void]$process.Start()
    if ($null -ne $StandardInputText) {
        $process.StandardInput.Write($StandardInputText)
        $process.StandardInput.Close()
    }
    $stdout = $process.StandardOutput.ReadToEnd()
    $stderr = $process.StandardError.ReadToEnd()
    $process.WaitForExit()
    [pscustomobject]@{ ExitCode = $process.ExitCode; StdOut = $stdout; StdErr = $stderr }
}

function Invoke-DeviceShell {
    param([string[]]$Command, [AllowNull()][string]$StandardInputText = $null)
    Invoke-AdbProcess -Arguments (@('-s', $Serial, 'shell') + $Command) -StandardInputText $StandardInputText
}

function Write-PrivateRunFile {
    param([string]$Package, [string]$FileName, [string]$Value)
    $directory = Invoke-DeviceShell -Command @('run-as', $Package, 'mkdir', '-p', 'files')
    if ($directory.ExitCode -ne 0) { throw 'Private synthetic run-state directory could not be prepared.' }
    $command = "run-as $Package sh -c 'cat > files/$FileName'"
    $result = Invoke-AdbProcess -Arguments @('-s', $Serial, 'shell', $command) -StandardInputText $Value
    if ($result.ExitCode -ne 0) { throw 'Private synthetic run-state handoff failed.' }
}

function Read-PrivateRunFile {
    param([string]$Package, [string]$FileName)
    if ($null -ne $syntheticScenario) {
        $value = if ($FileName -eq $readyFile) { $syntheticScenario.TargetReady } elseif ($FileName -eq $readyFileRepeat) { $syntheticScenario.TargetReadyRepeat } elseif ($FileName -eq $outcomeFileRepeat -or ($Case -ne 'repeat-copy' -and $FileName -eq $outcomeFile)) { $syntheticScenario.TargetReceipt } elseif ($FileName -eq $outcomeFile) { $syntheticScenario.PredecessorReceipt } else { $null }
        if ($FileName -eq $outcomeFile -and $Case -eq 'repeat-copy' -and $syntheticScenario.PredecessorReadFailure -eq 'PrivateReceiptUnreadable') { return '{invalid' }
        if ($null -eq $value) { return $null }
        return ConvertTo-Json -InputObject $value -Depth 8 -Compress
    }
    $result = Invoke-DeviceShell -Command @('run-as', $Package, 'cat', "files/$FileName")
    if ($result.ExitCode -ne 0) { return $null }
    $result.StdOut.Trim()
}

function Remove-PrivateRunFile {
    param([string]$Package, [string]$FileName)
    if ($null -ne $syntheticScenario) { return [bool]$syntheticScenario.CleanupSucceeded }
    $result = Invoke-DeviceShell -Command @('run-as', $Package, 'rm', '-f', "files/$FileName")
    $result.ExitCode -eq 0
}

function Get-PackagePid {
    param([string]$Package)
    if ($null -ne $syntheticScenario) {
        if ($Package -like '*clipboardObserver') { if ($syntheticScenario.InjectedFailureCode -eq 'ProcessIsolationFailed') { return 9999 }; return 4231 }
        if ($Package -eq $TargetPackage -and
            (($Case -eq 'process-termination' -and $targetKillRequested) -or ($Case -eq 'process-death' -and $targetWasStopped)) -and
            $syntheticScenario.ContainsKey('TargetPidAfterKill')) { return $syntheticScenario.TargetPidAfterKill }
        return 1234
    }
    $result = Invoke-DeviceShell -Command @('ps', '-A', '-o', 'PID,NAME')
    if ($result.ExitCode -ne 0) { return $null }
    foreach ($line in ($result.StdOut -split "`r?`n")) {
        if ($line -match '^\s*(\d+)\s+([^\s]+)') {
            $processName = $Matches[2]
            if ($processName -eq $Package -or $processName.StartsWith("$Package`:")) {
                return [int]$Matches[1]
            }
        }
    }
    return $null
}

function Start-Observer {
    param([string]$Mode, [AllowNull()][string]$ExpectedToken = $null)
    if ($null -ne $syntheticScenario) {
        if ($Mode -eq 'observe' -and $RequireEmptyClipboardPreflight -and -not $script:preflightObserverRecordConsumed) {
            $script:preflightObserverRecordConsumed = $true
            return [pscustomobject]$syntheticScenario.PreflightRecord
        }
        $controlSensitiveFlag = if ($syntheticScenario.ContainsKey('ControlSensitiveFlag')) { $syntheticScenario.ControlSensitiveFlag } else { $null }
        if ($Mode -eq 'control-match') { return [pscustomobject]@{capabilityControl='marker-match'; capabilityControlSensitiveFlag=$controlSensitiveFlag} }
        if ($Mode -eq 'control-mismatch') { return [pscustomobject]@{capabilityControl='replaced'; capabilityControlSensitiveFlag=$controlSensitiveFlag} }
        if ($Mode -eq 'clear-if-owned') {
            if ($syntheticScenario.TestCleanupFailureCode) { throw 'Observer result was unavailable.' }
            return [pscustomobject]$syntheticScenario.TestCleanupRecord
        }
        if ($syntheticScenario.InjectedFailureCode -eq 'ObserverResultUnavailable') { throw 'Observer result was unavailable.' }
        return [pscustomobject]$syntheticScenario.ObserverRecord
    }
    $script:activeStage = "observer-clear-$Mode-result"
    $oldResult = Invoke-DeviceShell -Command @('run-as', $TestPackage, 'rm', '-f', "files/$observerResultFile")
    if ($oldResult.ExitCode -ne 0) { throw 'Prior observer result could not be removed.' }
    $script:activeStage = "observer-launch-$Mode"
    $component = "$TestPackage/$ObserverActivity"
    $arguments = New-ClipboardObserverLaunchArguments -Component $component -RunId $RunId -Mode $Mode -ExpectedToken $ExpectedToken
    $start = Invoke-DeviceShell -Command $arguments
    if ($start.ExitCode -ne 0 -or $start.StdOut -notmatch 'Status: ok') {
        throw "Observer activity launch failed (exit $($start.ExitCode); $($start.StdOut.Trim()) $($start.StdErr.Trim()))."
    }
    $script:activeStage = "observer-wait-$Mode-result"
    $deadline = [DateTime]::UtcNow.AddSeconds(10)
    do {
        $json = Read-PrivateRunFile -Package $TestPackage -FileName $observerResultFile
        if ($json) {
            try {
                $record = $json | ConvertFrom-Json -ErrorAction Stop
                if ($record.runId -eq $RunId -and ($record.capabilityControl -ne 'not-run' -or $record.cleanupOutcome -ne 'not-requested')) { return $record }
                if ($record.runId -eq $RunId -and $Mode -eq 'observe') { return $record }
            } catch { }
        }
        Start-Sleep -Milliseconds 100
    } while ([DateTime]::UtcNow -lt $deadline)
    throw 'Observer result was unavailable.'
}

function Get-SanitizedPids {
    $observerName = "$TestPackage`:clipboardObserver"
    [pscustomobject]@{
        Target = Get-PackagePid -Package $TargetPackage
        Observer = Get-PackagePid -Package $observerName
    }
}

function Wait-TargetBackground {
    param([string]$Package)
    if ($null -ne $syntheticScenario) { return [bool]$syntheticScenario.TargetBackgroundConfirmed }
    $deadline = [DateTime]::UtcNow.AddSeconds(5)
    do {
        $activities = Invoke-DeviceShell -Command @('dumpsys', 'activity', 'activities')
        if ($activities.ExitCode -eq 0 -and
            $activities.StdOut -match '(?:topResumedActivity|mResumedActivity)[:=]\s*ActivityRecord\{[^}]*\s([A-Za-z0-9_.]+)/' -and
            $Matches[1] -ne $Package) {
            return $true
        }
        Start-Sleep -Milliseconds 100
    } while ([DateTime]::UtcNow -lt $deadline)
    return $false
}

try {
    $deviceState = Invoke-AdbProcess -Arguments @('-s', $Serial, 'get-state')
    if ($deviceState.ExitCode -ne 0 -or $deviceState.StdOut.Trim() -ne 'device') { throw 'Device is unavailable.' }
    if ($null -eq $syntheticScenario) {
        $deviceProperties = @{}
        foreach ($property in @('ro.build.fingerprint', 'ro.product.model', 'ro.build.characteristics', 'ro.hardware')) {
            $value = Invoke-DeviceShell -Command @('getprop', $property)
            if ($value.ExitCode -ne 0) { throw 'Device identity properties could not be read.' }
            $deviceProperties[$property] = $value.StdOut.Trim()
        }
        $deviceKind = Get-ClipboardDeviceKind `
            -Fingerprint $deviceProperties['ro.build.fingerprint'] `
            -Model $deviceProperties['ro.product.model'] `
            -Characteristics $deviceProperties['ro.build.characteristics'] `
            -Hardware $deviceProperties['ro.hardware']
        if ($deviceKind -eq 'unknown') { throw 'Device kind could not be classified from platform identity properties.' }
    }
    foreach ($package in @($TargetPackage, $TestPackage)) {
        $packagePath = Invoke-DeviceShell -Command @('pm', 'path', $package)
        if ($packagePath.ExitCode -ne 0 -or $packagePath.StdOut -notmatch 'package:') { throw 'Required package is not installed.' }
    }

    # run-as is required by the contract. A non-debuggable target makes the run Unverified.
    foreach ($package in @($TargetPackage, $TestPackage)) {
        $identity = Invoke-DeviceShell -Command @('run-as', $package, 'id')
        if ($identity.ExitCode -ne 0) { throw 'Required package does not permit controlled run-as access.' }
    }

    if ($RequireEmptyClipboardPreflight) {
        $script:activeStage = 'empty-clipboard-preflight'
        $preflightBytes = [Security.Cryptography.RandomNumberGenerator]::GetBytes(32)
        $preflightToken = [Convert]::ToHexString($preflightBytes).ToLowerInvariant()
        [Array]::Clear($preflightBytes, 0, $preflightBytes.Length)
        $preflight = Start-Observer -Mode 'observe' -ExpectedToken $preflightToken
        $emptyClipboardPreflight = [ordered]@{
            schemaVersion = 2
            runId = $RunId
            observerRunId = $preflight.runId
            cleanupOutcome = $preflight.cleanupOutcome
            capabilityControl = $preflight.capabilityControl
            elapsedRealtimeMs = $preflight.elapsedRealtimeMs
            classification = $preflight.classification
            sensitiveFlag = $preflight.sensitiveFlag
            sensitiveFlagPresent = $preflight.sensitiveFlagPresent
            ownershipTokenPresent = $preflight.ownershipTokenPresent
            windowFocused = $preflight.windowFocused
            deviceLocked = $preflight.deviceLocked
            noClipboardMutation = $preflight.cleanupOutcome -eq 'not-requested' -and $preflight.capabilityControl -eq 'not-run'
        }
        $preflightToken = $null
        if (-not (Test-ClipboardEmptyClipboardPreflight -Record $emptyClipboardPreflight -ExpectedRunId $RunId)) {
            throw 'Empty-clipboard preflight requires a same-run absent clip, focused observer, unlocked device, no cleanup request and no capability control execution.'
        }
    }

    $script:activeStage = 'private-token-handoff'
    $tokenBytes = [Security.Cryptography.RandomNumberGenerator]::GetBytes(32)
    $expectedToken = [Convert]::ToHexString($tokenBytes).ToLowerInvariant()
    [Array]::Clear($tokenBytes, 0, $tokenBytes.Length)
    Write-PrivateRunFile -Package $TargetPackage -FileName $targetTokenFile -Value $expectedToken
    $observerToken = $expectedToken
    if ($Case -eq 'repeat-copy') {
        $repeatTokenBytes = [Security.Cryptography.RandomNumberGenerator]::GetBytes(32)
        $expectedTokenRepeat = [Convert]::ToHexString($repeatTokenBytes).ToLowerInvariant()
        [Array]::Clear($repeatTokenBytes, 0, $repeatTokenBytes.Length)
        Write-PrivateRunFile -Package $TargetPackage -FileName $targetRepeatTokenFile -Value $expectedTokenRepeat
        $observerToken = $expectedTokenRepeat
    }
    if ($Case -eq 'copy-rejected') {
        $unconfirmedTokenBytes = [Security.Cryptography.RandomNumberGenerator]::GetBytes(32)
        $expectedTokenUnconfirmed = [Convert]::ToHexString($unconfirmedTokenBytes).ToLowerInvariant()
        [Array]::Clear($unconfirmedTokenBytes, 0, $unconfirmedTokenBytes.Length)
        Write-PrivateRunFile -Package $TargetPackage -FileName $targetUnconfirmedTokenFile -Value $expectedTokenUnconfirmed
        $rejectTokenBytes = [Security.Cryptography.RandomNumberGenerator]::GetBytes(32)
        $expectedTokenReject = [Convert]::ToHexString($rejectTokenBytes).ToLowerInvariant()
        [Array]::Clear($rejectTokenBytes, 0, $rejectTokenBytes.Length)
        Write-PrivateRunFile -Package $TargetPackage -FileName $targetRejectTokenFile -Value $expectedTokenReject
        $observerToken = $expectedTokenUnconfirmed
    }
    Write-PrivateRunFile -Package $TestPackage -FileName $observerTokenFile -Value $observerToken
    $observerReset = Invoke-DeviceShell -Command @('am', 'force-stop', $TestPackage)
    if ($observerReset.ExitCode -ne 0) { throw 'Observer process could not be reset before controls.' }

    $script:activeStage = 'positive-capability-control'
    $controlMatch = Start-Observer -Mode 'control-match'
    if ($controlMatch.capabilityControl -ne 'marker-match') { throw 'Observer positive control failed.' }
    if ($controlMatch.capabilityControlSensitiveFlag -ne $true) { throw 'Observer positive control did not confirm EXTRA_IS_SENSITIVE.' }
    $script:activeStage = 'mismatch-capability-control'
    $controlMismatch = Start-Observer -Mode 'control-mismatch'
    if ($controlMismatch.capabilityControl -ne 'replaced') { throw 'Observer mismatch control failed.' }
    if ($controlMismatch.capabilityControlSensitiveFlag -ne $true) { throw 'Observer mismatch control did not confirm EXTRA_IS_SENSITIVE.' }

    $script:activeStage = 'target-synthetic-copy-launch'
    $targetComponent = "$TargetPackage/com.chimali.security.ClipboardTargetCopyActivity"
    $targetStart = Invoke-DeviceShell -Command @(
        'am', 'start', '-W', '-n', $targetComponent,
        '--es', 'com.chimali.security.extra.RUN_ID', $RunId
    )
    if ($targetStart.ExitCode -ne 0 -or $targetStart.StdOut -notmatch 'Status: ok') { throw 'Target synthetic-copy activity launch failed.' }
    $script:activeStage = 'target-synthetic-copy-ready-barrier'
    $targetReadyJson = $null
    $readyDeadline = [DateTime]::UtcNow.AddSeconds(15)
    do {
        $targetReadyJson = Read-PrivateRunFile -Package $TargetPackage -FileName $readyFile
        if ($targetReadyJson) { break }
        Start-Sleep -Milliseconds 100
    } while ([DateTime]::UtcNow -lt $readyDeadline)
    if (-not $targetReadyJson) { throw 'Target-ready receipt was unavailable.' }
    $targetReady = $targetReadyJson | ConvertFrom-Json -ErrorAction Stop
    $copyCallStarted = [long]$targetReady.copyCallStartedElapsedMs
    $publicationElapsed = [long]$targetReady.publicationElapsedMs
    $copyCallReturned = [long]$targetReady.copyCallReturnedElapsedMs
    $scheduledElapsed = [long]$targetReady.scheduledElapsedMs
    if ($targetReady.runId -ne $RunId -or $targetReady.publication -ne 'MetadataConfirmed' -or
        $targetReady.targetWindowFocused -ne $true -or $copyCallStarted -le 0 -or
        $copyCallStarted -gt $publicationElapsed -or $publicationElapsed -gt $copyCallReturned -or
        $scheduledElapsed - $publicationElapsed -ne 30000) {
        throw 'Target-ready receipt did not confirm a focused synthetic candidate with a valid 30-second schedule.'
    }
    $targetPidBefore = Get-PackagePid -Package $TargetPackage
    if (-not $targetPidBefore) { throw 'Target process was not observable after its ready barrier.' }

    if ($Case -eq 'process-death') {
        $script:activeStage = 'target-process-stop'
        $stop = Invoke-DeviceShell -Command @('am', 'force-stop', $TargetPackage)
        if ($stop.ExitCode -ne 0) { throw 'Target process stop failed.' }
        $targetWasStopped = $true
        if (Get-PackagePid -Package $TargetPackage) { throw 'Target process remained alive after force-stop.' }
        if ($WaitPastScheduledDeadline -and $null -eq $syntheticScenario) {
            $script:activeStage = 'wait-past-scheduled-deadline'
            Start-Sleep -Seconds 31
        }
        $script:activeStage = 'post-stop-observation'
    } elseif ($Case -eq 'process-termination') {
        $script:activeStage = 'target-process-background'
        $homeKeyResult = Invoke-DeviceShell -Command @('input', 'keyevent', 'KEYCODE_HOME')
        if ($homeKeyResult.ExitCode -ne 0) { throw 'Home key injection failed before ordinary process termination.' }
        if (-not (Wait-TargetBackground -Package $TargetPackage)) { throw 'Target foreground state remained before ordinary process termination.' }
        $targetBackgroundConfirmed = $true
        $script:activeStage = 'target-process-kill'
        Start-Sleep -Seconds 2
        $kill = Invoke-DeviceShell -Command @('am', 'kill', $TargetPackage)
        if ($kill.ExitCode -ne 0) { throw 'Target process kill failed.' }
        $targetKillRequested = $true
        $terminationDeadline = [DateTime]::UtcNow.AddSeconds(5)
        while ([DateTime]::UtcNow -lt $terminationDeadline -and (Get-PackagePid -Package $TargetPackage)) {
            Start-Sleep -Milliseconds 250
        }
        if (Get-PackagePid -Package $TargetPackage) { throw 'Target process remained alive after am kill.' }
        $targetWasKilled = $true
        if ($WaitPastScheduledDeadline -and $null -eq $syntheticScenario) {
            # The app's scheduled time is 30 seconds after publication, which
            # precedes process termination. Waiting a further 31 seconds gives
            # the independent observer a conservative post-deadline checkpoint.
            $script:activeStage = 'wait-past-scheduled-deadline'
            Start-Sleep -Seconds 31
        }
        $script:activeStage = 'post-termination-observation'
    } else {
        if ($Case -eq 'app-switch') {
            $script:activeStage = 'target-app-switch'
            $homeKeyResult = Invoke-DeviceShell -Command @('input', 'keyevent', 'KEYCODE_HOME')
            if ($homeKeyResult.ExitCode -ne 0) { throw 'Home key injection failed during app switch.' }
            if (-not (Wait-TargetBackground -Package $TargetPackage)) { throw 'Target foreground state remained after app switch.' }
            $targetBackgroundConfirmed = $true
        }
        if ($Case -eq 'locked-sleep') {
            $script:activeStage = 'target-screen-sleep'
            $sleepKey = Invoke-DeviceShell -Command @('input', 'keyevent', 'KEYCODE_SLEEP')
            if ($sleepKey.ExitCode -ne 0) { throw 'Sleep key injection failed.' }
            $deviceSlept = $true
            $sleptDuringDeadline = $true
            Start-Sleep -Seconds 2
        }
        if ($Case -eq 'clipboard-replaced') {
            $script:activeStage = 'observer-replacement-injection'
            $replacement = Start-Observer -Mode 'control-mismatch'
            if ($replacement.capabilityControl -ne 'replaced') { throw 'Observer replacement injection failed.' }
            if ($replacement.capabilityControlSensitiveFlag -ne $true) { throw 'Observer replacement control did not confirm EXTRA_IS_SENSITIVE.' }
            $controlMismatch = $replacement
            $replacementInjected = $true
        }
        if ($Case -eq 'manual-clear') {
            $script:activeStage = 'target-manual-clear-request'
            $manualClear = Invoke-DeviceShell -Command @(
                'am', 'start', '-W', '-f', '0x08000000', '-n', "$TargetPackage/com.chimali.security.ClipboardTargetCopyActivity",
                '--es', 'com.chimali.security.extra.RUN_ID', $RunId,
                '--es', 'com.chimali.security.extra.ACTION', 'manual-clear'
            )
            if ($manualClear.ExitCode -ne 0 -or $manualClear.StdOut -notmatch 'Status: ok') { throw 'Manual clear activity launch failed.' }
        }
        if ($Case -eq 'repeat-copy') {
            $script:activeStage = 'target-repeat-copy-request'
            $repeatCopy = Invoke-DeviceShell -Command @(
                'am', 'start', '-W', '-f', '0x08000000', '-n', "$TargetPackage/com.chimali.security.ClipboardTargetCopyActivity",
                '--es', 'com.chimali.security.extra.RUN_ID', $RunId,
                '--es', 'com.chimali.security.extra.ACTION', 'repeat-copy'
            )
            if ($repeatCopy.ExitCode -ne 0 -or $repeatCopy.StdOut -notmatch 'Status: ok') { throw 'Repeat copy activity launch failed.' }
            $script:activeStage = 'target-repeat-copy-ready-barrier'
            $targetReadyRepeatJson = $null
            $repeatReadyDeadline = [DateTime]::UtcNow.AddSeconds(15)
            do {
                $targetReadyRepeatJson = Read-PrivateRunFile -Package $TargetPackage -FileName $readyFileRepeat
                if ($targetReadyRepeatJson) { break }
                Start-Sleep -Milliseconds 100
            } while ([DateTime]::UtcNow -lt $repeatReadyDeadline)
            if (-not $targetReadyRepeatJson) { throw 'Repeat target-ready receipt was unavailable.' }
            $targetReadyRepeat = $targetReadyRepeatJson | ConvertFrom-Json -ErrorAction Stop
            $repeatCopyStarted = [long]$targetReadyRepeat.copyCallStartedElapsedMs
            $repeatPublication = [long]$targetReadyRepeat.publicationElapsedMs
            $repeatCopyReturned = [long]$targetReadyRepeat.copyCallReturnedElapsedMs
            $repeatScheduled = [long]$targetReadyRepeat.scheduledElapsedMs
            if ($targetReadyRepeat.runId -ne $RunId -or $targetReadyRepeat.publication -ne 'MetadataConfirmed' -or
                $targetReadyRepeat.generation -eq $targetReady.generation -or
                $repeatCopyStarted -le 0 -or $repeatCopyStarted -gt $repeatPublication -or
                $repeatPublication -gt $repeatCopyReturned -or $repeatScheduled - $repeatPublication -ne 30000) {
                throw 'Repeat target-ready receipt did not confirm a second focused synthetic candidate with a valid 30-second schedule.'
            }
        }
        if ($Case -eq 'copy-rejected') {
            $script:activeStage = 'target-unconfirmed-copy-request'
            $unconfirmedCopy = Invoke-DeviceShell -Command @(
                'am', 'start', '-W', '-f', '0x08000000', '-n', "$TargetPackage/com.chimali.security.ClipboardTargetCopyActivity",
                '--es', 'com.chimali.security.extra.RUN_ID', $RunId,
                '--es', 'com.chimali.security.extra.ACTION', 'unconfirmed-copy'
            )
            if ($unconfirmedCopy.ExitCode -ne 0 -or $unconfirmedCopy.StdOut -notmatch 'Status: ok') { throw 'Unconfirmed copy activity launch failed.' }
            $script:activeStage = 'target-unconfirmed-copy-ready-barrier'
            $unconfirmedReadyJson = $null
            $unconfirmedReadyDeadline = [DateTime]::UtcNow.AddSeconds(15)
            do {
                $unconfirmedReadyJson = Read-PrivateRunFile -Package $TargetPackage -FileName $readyFileUnconfirmed
                if ($unconfirmedReadyJson) { break }
                Start-Sleep -Milliseconds 100
            } while ([DateTime]::UtcNow -lt $unconfirmedReadyDeadline)
            if (-not $unconfirmedReadyJson) { throw 'Unconfirmed-copy receipt was unavailable.' }
            $targetReadyUnconfirmed = $unconfirmedReadyJson | ConvertFrom-Json -ErrorAction Stop
            if ($targetReadyUnconfirmed.runId -ne $RunId -or $targetReadyUnconfirmed.publication -ne 'Unconfirmed') {
                throw 'Unconfirmed-copy precondition was not reproduced.'
            }
            $script:activeStage = 'target-reject-copy-request'
            $rejectCopy = Invoke-DeviceShell -Command @(
                'am', 'start', '-W', '-f', '0x08000000', '-n', "$TargetPackage/com.chimali.security.ClipboardTargetCopyActivity",
                '--es', 'com.chimali.security.extra.RUN_ID', $RunId,
                '--es', 'com.chimali.security.extra.ACTION', 'reject-copy'
            )
            if ($rejectCopy.ExitCode -ne 0 -or $rejectCopy.StdOut -notmatch 'Status: ok') { throw 'Reject copy activity launch failed.' }
            $script:activeStage = 'target-reject-copy-ready-barrier'
            $rejectReadyJson = $null
            $rejectReadyDeadline = [DateTime]::UtcNow.AddSeconds(15)
            do {
                $rejectReadyJson = Read-PrivateRunFile -Package $TargetPackage -FileName $readyFileReject
                if ($rejectReadyJson) { break }
                Start-Sleep -Milliseconds 100
            } while ([DateTime]::UtcNow -lt $rejectReadyDeadline)
            if (-not $rejectReadyJson) { throw 'Reject-copy receipt was unavailable.' }
            $targetReadyReject = $rejectReadyJson | ConvertFrom-Json -ErrorAction Stop
            if ($targetReadyReject.runId -ne $RunId -or $targetReadyReject.publication -ne 'CopyUnavailable' -or
                $targetReadyReject.failureClass -ne 'CopyAdmissionRejected') {
                throw 'Copy admission was not rejected while unconfirmed work was pending.'
            }
        }
        if ($Case -ne 'copy-rejected') {
        $script:activeStage = 'scheduled-attempt-wait'
        $targetOutcomeJson = $null
        $attemptDeadline = [DateTime]::UtcNow.AddSeconds(45)
        $waitOutcomeFile = if ($Case -eq 'repeat-copy') { $outcomeFileRepeat } else { $outcomeFile }
        do {
            $targetOutcomeJson = Read-PrivateRunFile -Package $TargetPackage -FileName $waitOutcomeFile
            if ($targetOutcomeJson) { break }
            Start-Sleep -Milliseconds 200
        } while ([DateTime]::UtcNow -lt $attemptDeadline)
        if (-not $targetOutcomeJson -and $Case -in @('app-switch', 'locked-sleep', 'clipboard-replaced')) {
            $targetOutcome = [pscustomobject]@{
                runId = $RunId
                generation = $targetReady.generation
                scheduledElapsedMs = $targetReady.scheduledElapsedMs
                terminalStatusElapsedMs = $null
                outcome = 'NoTerminalOutcomeObserved'
            }
        } else {
            if (-not $targetOutcomeJson) { throw 'Scheduled cleanup outcome was unavailable.' }
            $targetOutcome = $targetOutcomeJson | ConvertFrom-Json -ErrorAction Stop
            $expectedGeneration = if ($Case -eq 'repeat-copy') { $targetReadyRepeat.generation } else { $targetReady.generation }
            $expectedScheduled = if ($Case -eq 'repeat-copy') { [long]$targetReadyRepeat.scheduledElapsedMs } else { [long]$targetReady.scheduledElapsedMs }
            if (-not (Test-ClipboardReceiptIdentity -Receipt $targetOutcome -RunId $RunId `
                -Generation $expectedGeneration -ScheduledElapsedMs $expectedScheduled)) {
                throw 'Scheduled cleanup receipt identity did not match the ready receipt.'
            }
            if ($Case -eq 'repeat-copy') {
                # Validate that the prior generation was superseded before
                # accepting any timing data from the candidate generation.
                $repeatPredecessorValidated = $false
                $supersededJson = Read-PrivateRunFile -Package $TargetPackage -FileName $outcomeFile
                $readFailure = $null
                if (-not $supersededJson) { $readFailure = 'PrivateReceiptUnavailable' }
                else {
                    try { $supersededOutcome = $supersededJson | ConvertFrom-Json -ErrorAction Stop }
                    catch { $readFailure = 'PrivateReceiptUnreadable' }
                }
                $predecessorDisposition = Get-ClipboardPredecessorReceiptDisposition -Receipt $supersededOutcome `
                    -RunId $RunId -Generation ([long]$targetReady.generation) `
                    -ScheduledElapsedMs ([long]$targetReady.scheduledElapsedMs) -ReadFailure $readFailure
                if (-not $predecessorDisposition.available) { throw 'First-generation supersession receipt was unavailable or unreadable.' }
                if (-not $predecessorDisposition.matches) { throw 'First-generation supersession receipt identity or outcome mismatched.' }
                $repeatPredecessorValidated = $true
            }
            $callbackElapsed = $targetOutcome.callbackElapsedMs
            $ownershipElapsed = $targetOutcome.ownershipCheckElapsedMs
            $clearElapsed = $targetOutcome.clearAttemptElapsedMs
            $timingVerification = Get-ClipboardTimingDisposition `
                -ScheduledElapsedMs $expectedScheduled `
                -CallbackElapsedMs $callbackElapsed `
                -OwnershipCheckElapsedMs $ownershipElapsed `
                -ClearAttemptElapsedMs $clearElapsed `
                -Outcome $targetOutcome.outcome
            if ($timingVerification -eq 'Failed') {
                throw 'Clipboard cleanup execution timestamps violated the deadline or event ordering.'
            }
            if ($timingVerification -eq 'Unavailable' -and $targetOutcome.outcome -ne 'Interrupted') {
                $timingVerification = 'unverified'
            }
            $allowedOutcomes = @('ClearRequestSubmitted', 'ClearRejected', 'Interrupted', 'SkippedReplaced', 'SkippedOwnershipUnavailable')
            if ($Case -eq 'manual-clear') { $allowedOutcomes += 'ManualClearSubmitted' }
            if ($targetOutcome.outcome -notin $allowedOutcomes) {
                throw 'Scheduled cleanup outcome was not a terminal automatic result.'
            }
            if ($Case -eq 'scheduled-attempt' -and $targetOutcome.outcome -notin @('ClearRequestSubmitted', 'ClearRejected', 'Interrupted')) {
                throw 'Focused matching candidate did not submit the scheduled clear request.'
            }
            if ($Case -eq 'manual-clear' -and $targetOutcome.outcome -ne 'ManualClearSubmitted') {
                throw 'Manual clear request did not produce a manual clear outcome.'
            }
            $attemptOutcomeObserved = $true
        }
        if ($Case -eq 'locked-sleep') {
            $script:activeStage = 'target-screen-wake'
            $wakeKey = Invoke-DeviceShell -Command @('input', 'keyevent', 'KEYCODE_WAKEUP')
            if ($wakeKey.ExitCode -ne 0) { throw 'Wake key injection failed.' }
            Start-Sleep -Seconds 1
            [void](Invoke-DeviceShell -Command @('input', 'keyevent', '82'))
            Start-Sleep -Milliseconds 500
            [void](Invoke-DeviceShell -Command @('input', 'keyevent', '82'))
            $keyguard = Invoke-DeviceShell -Command @('dumpsys', 'window')
            if ($keyguard.StdOut -match 'mDreamingLockscreen=true') {
                $secureKeyguardObservedAfterWake = $true
                if ($ManualUnlockTimeoutSeconds -gt 0) {
                    $unlockDeadline = [DateTime]::UtcNow.AddSeconds($ManualUnlockTimeoutSeconds)
                    do {
                        Start-Sleep -Milliseconds 500
                        $keyguard = Invoke-DeviceShell -Command @('dumpsys', 'window')
                        if ($keyguard.StdOut -notmatch 'mDreamingLockscreen=true') {
                            $manualUnlockObserved = $true
                            break
                        }
                    } while ([DateTime]::UtcNow -lt $unlockDeadline)
                }
                if ($keyguard.StdOut -match 'mDreamingLockscreen=true') {
                    throw 'Secure keyguard remained after wake; observer cannot launch.'
                }
            }
            $deviceSlept = $false
        }
        }
        $script:activeStage = if ($attemptOutcomeObserved) { 'scheduled-attempt-observation' } else { 'background-interruption-observation' }
    }
    $observation = Start-Observer -Mode 'observe'
    if ($Case -in @('process-death', 'process-termination') -and $WaitPastScheduledDeadline) {
        $observedElapsedMs = if ($null -ne $observation.elapsedRealtimeMs) { [long]$observation.elapsedRealtimeMs } else { -1L }
        $scheduledDeadlineObserved = $observedElapsedMs -ge [long]$targetReady.scheduledElapsedMs
        $timingVerification = if ($scheduledDeadlineObserved) { 'Verified' } else { 'Unavailable' }
    }
    if ($Case -eq 'clipboard-replaced' -and $observation.classification -eq 'replaced') {
        # The observer deliberately installed this synthetic mismatch clip. Clear it only after
        # the observer rechecks the same test-only ownership token; never clear an arbitrary
        # replacement or use the target app's token for this separate fixture entry.
        $script:activeStage = 'synthetic-replacement-clipboard-cleanup'
        $testCleanup = Start-Observer -Mode 'clear-if-owned' -ExpectedToken $controlMismatchToken
        $cleanupClassification = [string]$testCleanup.classification
        $cleanupOutcome = [string]$testCleanup.cleanupOutcome
        if ($cleanupOutcome -eq 'clear-request-submitted' -and $cleanupClassification -eq 'absent') {
            $syntheticMarkerCleanupStatus = 'verified-absent-after-clear-request'
        } elseif ($cleanupOutcome -eq 'skipped-replaced-or-absent' -and $cleanupClassification -in @('absent', 'replaced')) {
            $syntheticMarkerCleanupStatus = 'marker-replaced-after-safe-skip'
        } else {
            $syntheticMarkerCleanupStatus = 'unverified'
        }
    } elseif ($observation.classification -eq 'marker-match') {
        $syntheticMarkerCleanupStatus = 'unverified'
        $script:activeStage = 'synthetic-clipboard-cleanup'
        $testCleanup = Start-Observer -Mode 'clear-if-owned'
        $cleanupClassification = [string]$testCleanup.classification
        $cleanupOutcome = [string]$testCleanup.cleanupOutcome
        switch ($cleanupOutcome) {
            'clear-request-submitted' {
                $syntheticMarkerCleanupStatus = switch ($cleanupClassification) {
                    'absent' { 'verified-absent-after-clear-request'; break }
                    'replaced' { 'marker-replaced-after-clear-request'; break }
                    'marker-match' { 'marker-still-present-after-clear-request'; break }
                    default { 'unverified' }
                }
                break
            }
            'skipped-replaced-or-absent' {
                $syntheticMarkerCleanupStatus = switch ($cleanupClassification) {
                    'absent' { 'marker-absent-after-safe-skip'; break }
                    'replaced' { 'marker-replaced-after-safe-skip'; break }
                    default { 'unverified' }
                }
                break
            }
            'skipped-ownership-unavailable' {
                $syntheticMarkerCleanupStatus = switch ($cleanupClassification) {
                    'absent' { 'marker-absent-after-ownership-skip'; break }
                    'replaced' { 'marker-replaced-after-ownership-skip'; break }
                    'marker-match' { 'marker-still-present'; break }
                    default { 'unverified' }
                }
                break
            }
            default { $syntheticMarkerCleanupStatus = 'unverified' }
        }
    } elseif ($observation.classification -in @('absent','replaced')) {
        $syntheticMarkerCleanupStatus = 'marker-not-present-at-observation'
    } else {
        $syntheticMarkerCleanupStatus = 'unverified'
    }
    if ($Case -eq 'manual-clear' -and $observation.classification -ne 'absent') {
        throw 'Manual clear was not independently observed as absent.'
    }
    if ($Case -eq 'repeat-copy' -and $targetOutcome.outcome -eq 'ClearRequestSubmitted' -and $observation.classification -ne 'absent') {
        throw 'Repeated copy scheduled clear was not independently observed as absent.'
    }
    if ($Case -eq 'copy-rejected' -and $observation.classification -ne 'marker-match') {
        throw 'Retained unconfirmed clipboard clip was not independently observed.'
    }
    $pids = Get-SanitizedPids
    $observerPid = [int]$observation.observerPid
    if (($Case -in @('process-death', 'process-termination') -and $pids.Target) -or
        ($Case -in @('scheduled-attempt', 'app-switch', 'locked-sleep', 'clipboard-replaced', 'manual-clear', 'repeat-copy', 'copy-rejected') -and -not $pids.Target) -or
        -not $pids.Observer -or $pids.Observer -ne $observerPid) {
        throw 'Target/observer process-isolation check failed.'
    }

    if ($Case -in @('scheduled-attempt', 'app-switch', 'locked-sleep') -and $targetOutcome.outcome -eq 'ClearRequestSubmitted' -and
        $observation.classification -notin @('absent', 'marker-match', 'replaced', 'inaccessible')) {
        throw 'Scheduled cleanup observation was outside the classification contract.'
    }

    $auditDisposition = $null
    if ($Case -in @('scheduled-attempt', 'clipboard-replaced', 'app-switch', 'locked-sleep', 'repeat-copy')) {
        $scheduledForDisposition = if ($Case -eq 'repeat-copy') { [long]$targetReadyRepeat.scheduledElapsedMs } else { [long]$targetReady.scheduledElapsedMs }
        $auditDisposition = New-ClipboardObservationAuditDisposition -Case $Case -TargetReceipt $targetOutcome `
            -Outcome $targetOutcome.outcome -ObserverRecord $observation `
            -Observation $observation.classification -AttemptObserved $attemptOutcomeObserved `
            -ScheduledElapsedMs $scheduledForDisposition -CallbackElapsedMs $callbackElapsed `
            -OwnershipCheckElapsedMs $ownershipElapsed -ClearAttemptElapsedMs $clearElapsed
    }
    if ($behaviorFailure -and $null -ne $auditDisposition) {
        $auditDisposition.status = 'Failed (scoped clipboard behavior assertion)'
        $auditDisposition.behaviorFailure = $true
    }
    $caseStatus = if ($null -ne $auditDisposition) {
        $auditDisposition.status
    } elseif ($Case -eq 'process-death') {
        if (-not $attemptOutcomeObserved) {
            "Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as $($observation.classification))"
        } else {
            "Observed (force-stop terminal cleanup outcome observed; clipboard independently observed as $($observation.classification))"
        }
    } elseif ($Case -eq 'process-termination' -and $WaitPastScheduledDeadline -and -not $scheduledDeadlineObserved) {
        'Unverified (scheduled cleanup deadline not reached at observation)'
    } elseif ($Case -eq 'process-termination' -and $observation.classification -eq 'inaccessible') {
        'Unverified (clipboard state inaccessible after process termination)'
    } elseif ($Case -eq 'process-termination' -and $WaitPastScheduledDeadline) {
        "Observed (ordinary process terminated; clipboard independently observed as $($observation.classification) after scheduled deadline)"
    } elseif ($Case -eq 'process-termination') {
        "Observed (ordinary process terminated; clipboard independently observed as $($observation.classification) before scheduled deadline)"
    } elseif ($Case -eq 'manual-clear' -and $attemptOutcomeObserved) {
        "Passed (manual clear submitted; clipboard independently observed as $($observation.classification))"
    } elseif ($Case -eq 'manual-clear') {
        'Unverified (manual clear; no cleanup outcome observed)'
    } elseif ($Case -eq 'copy-rejected') {
        'Passed (copy admission rejected while unconfirmed work was pending; retained clip observed)'
    } else {
        'Unverified (no classification rule for case)'
    }
    if ($caseStatus.StartsWith('Failed', [StringComparison]::Ordinal)) { $behaviorFailure = $true }
    $record = [ordered]@{
        runId = $RunId
        executionMode = $executionMode
        deviceKind = $deviceKind
        fixtureId = $RunId
        case = $Case
        targetPackage = $TargetPackage
        testPackage = $TestPackage
        targetPidBeforeCase = $targetPidBefore
        targetPidAfterStop = if ($targetWasStopped -or $targetWasKilled) { $pids.Target } else { $null }
        targetTerminationMethod = if ($targetWasStopped) { 'ForceStop' } elseif ($targetWasKilled) { 'AmKillBackgroundProcess' } else { $null }
        targetPidDuringObservation = $pids.Target
        observerPid = $observerPid
        targetReady = $targetReady
        targetReadyRepeat = $targetReadyRepeat
        targetReadyUnconfirmed = $targetReadyUnconfirmed
        targetReadyReject = $targetReadyReject
        targetOutcome = if ($null -ne $auditDisposition) { $auditDisposition.targetOutcome } else { $targetOutcome }
        timingVerification = if ($null -ne $auditDisposition) { $auditDisposition.timingVerification } else { $timingVerification }
        clearRejectedAttemptObserved = if ($null -ne $auditDisposition) { $auditDisposition.clearRejectedAttemptObserved } else { [bool]($attemptOutcomeObserved -and $targetOutcome.outcome -eq 'ClearRejected') }
        interruptedAttemptObserved = if ($null -ne $auditDisposition) { $auditDisposition.interruptedAttemptObserved } else { [bool]($attemptOutcomeObserved -and $targetOutcome.outcome -eq 'Interrupted') }
        supersededOutcome = $supersededOutcome
        attemptOutcomeObserved = $attemptOutcomeObserved
        terminalOutcomeStatus = if ($Case -in @('process-death', 'process-termination', 'app-switch', 'locked-sleep', 'clipboard-replaced') -and -not $attemptOutcomeObserved) { 'NoTerminalOutcomeObserved' } else { 'Observed' }
        matchControl = $controlMatch
        mismatchControl = $controlMismatch
        observation = if ($null -ne $auditDisposition) { $auditDisposition.observation } else { $observation }
        emptyClipboardPreflight = $emptyClipboardPreflight
        testCleanup = $testCleanup
        syntheticMarkerCleanupStatus = $syntheticMarkerCleanupStatus
        targetForceStopped = $targetWasStopped
        targetProcessKillRequested = $targetKillRequested
        targetProcessKilled = $targetWasKilled
        targetBackgroundConfirmed = $targetBackgroundConfirmed
        waitPastScheduledDeadline = [bool]$WaitPastScheduledDeadline
        scheduledDeadlineObserved = $scheduledDeadlineObserved
        sleptDuringDeadline = $sleptDuringDeadline
        secureKeyguardObservedAfterWake = $secureKeyguardObservedAfterWake
        manualUnlockTimeoutSeconds = $ManualUnlockTimeoutSeconds
        manualUnlockObserved = $manualUnlockObserved
        status = $caseStatus
        behaviorFailure = if ($null -ne $auditDisposition) { $auditDisposition.behaviorFailure } else { $behaviorFailure }
    }
} catch {
    $failureCode = switch -Regex ($_.Exception.Message) {
        'Target process kill failed|Target process remained alive after am kill' { 'TargetProcessTerminationFailed'; break }
        'Home key injection failed before ordinary process termination|Target foreground state remained before ordinary process termination' { 'TargetBackgroundNotConfirmed'; break }
        'Target-ready receipt|Focused matching candidate did not submit|Scheduled cleanup outcome|Clipboard cleanup execution timestamps|Ownership replacement skip did not match|Repeat target-ready receipt|identity or outcome mismatched|scheduled clear was not independently observed|admission was not rejected|Unconfirmed-copy precondition' {
            $behaviorFailure = $true
            'ScopedClipboardBehaviorFailure'
            break
        }
        'supersession receipt was unavailable or unreadable' { 'PredecessorReceiptUnavailable'; break }
        'process-isolation check failed' { 'ProcessIsolationFailed'; break }
        'Home key injection' { 'HomeKeyInjectionFailed'; break }
        'Sleep key injection' { 'ScreenSleepInjectionFailed'; break }
        'Wake key injection' { 'ScreenWakeInjectionFailed'; break }
        'Secure keyguard remained' { 'SecureKeyguardRemained'; break }
        'Target foreground state' { 'TargetBackgroundNotConfirmed'; break }
        'null-valued expression' { if ($script:activeStage -eq 'target-app-switch') { 'TargetBackgroundProbeFailed' } else { 'ObserverPreflightFailed' }; break }
        'run-as|controlled run-as' { 'ControlledPackageAccessUnavailable'; break }
        'Prior observer result' { 'PriorResultCleanupFailed'; break }
        'Observer activity launch' { 'ObserverLaunchFailed'; break }
        'Observer result was unavailable' { 'ObserverResultUnavailable'; break }
        'Observer positive control' { 'ObserverPositiveControlFailed'; break }
        default { 'ObserverPreflightFailed' }
    }
    $auditDisposition = $null
    if ($null -ne $targetOutcome -and $Case -in @('scheduled-attempt', 'clipboard-replaced', 'app-switch', 'locked-sleep', 'repeat-copy')) {
        $scheduledForDisposition = if ($Case -eq 'repeat-copy' -and $null -ne $targetReadyRepeat) { [long]$targetReadyRepeat.scheduledElapsedMs } elseif ($null -ne $targetReady) { [long]$targetReady.scheduledElapsedMs } else { $null }
        $expectedGeneration = if ($Case -eq 'repeat-copy' -and $null -ne $targetReadyRepeat) { [long]$targetReadyRepeat.generation } elseif ($null -ne $targetReady) { [long]$targetReady.generation } else { $null }
        $identityValidated = $null -ne $expectedGeneration -and
            (Test-ClipboardReceiptIdentity -Receipt $targetOutcome -RunId $RunId `
                -Generation $expectedGeneration -ScheduledElapsedMs $scheduledForDisposition)
        $predecessorUnavailable = $Case -eq 'repeat-copy' -and $null -ne $predecessorDisposition -and
            -not $predecessorDisposition.available
        if ($predecessorUnavailable) { $scheduledForDisposition = $null }
        if ($Case -eq 'repeat-copy' -and -not $repeatPredecessorValidated -and -not $predecessorUnavailable) { $identityValidated = $false }
        if (-not $identityValidated) {
            if (-not $predecessorUnavailable) {
                $behaviorFailure = $true
                $failureCode = 'ScopedClipboardBehaviorFailure'
            } else {
                $failureCode = 'PredecessorReceiptUnavailable'
            }
            $scheduledForDisposition = $null
        }
        $auditDisposition = New-ClipboardObservationAuditDisposition -Case $Case -TargetReceipt $targetOutcome `
            -Outcome $targetOutcome.outcome -ObserverRecord $observation `
            -Observation $(if ($null -ne $observation) { $observation.classification } else { $null }) `
            -AttemptObserved $attemptOutcomeObserved -ScheduledElapsedMs $scheduledForDisposition `
            -CallbackElapsedMs $callbackElapsed -OwnershipCheckElapsedMs $ownershipElapsed `
            -ClearAttemptElapsedMs $clearElapsed `
            -ObservationFailure $(if ($failureCode -like 'Observer*') { $failureCode } else { $null })
        if ($auditDisposition.behaviorFailure) { $behaviorFailure = $true }
        if ($behaviorFailure) { $auditDisposition.status = 'Failed (scoped clipboard behavior assertion)' }
    }
    $record = [ordered]@{
        runId = $RunId
        executionMode = $executionMode
        deviceKind = $deviceKind
        fixtureId = $RunId
        case = $Case
        targetPackage = $TargetPackage
        testPackage = $TestPackage
        failedAt = $script:activeStage
        matchControl = $controlMatch
        mismatchControl = $controlMismatch
        targetReady = $targetReady
        targetReadyRepeat = $targetReadyRepeat
        targetReadyUnconfirmed = $targetReadyUnconfirmed
        targetReadyReject = $targetReadyReject
        targetOutcome = if ($null -ne $auditDisposition) { $auditDisposition.targetOutcome } else { $targetOutcome }
        supersededOutcome = $supersededOutcome
        timingVerification = if ($null -ne $auditDisposition) { $auditDisposition.timingVerification } else { $timingVerification }
        observation = if ($null -ne $auditDisposition) { $auditDisposition.observation } else { $observation }
        emptyClipboardPreflight = $emptyClipboardPreflight
        testCleanup = $testCleanup
        syntheticMarkerCleanupStatus = $syntheticMarkerCleanupStatus
        observationFailure = if ($null -ne $auditDisposition) { $auditDisposition.observationFailure } elseif ($failureCode -like 'Observer*') { $failureCode } else { $null }
        attemptOutcomeObserved = if ($null -ne $auditDisposition) { $auditDisposition.attemptOutcomeObserved } else { $attemptOutcomeObserved }
        terminalOutcomeStatus = if ($Case -in @('process-death', 'process-termination', 'app-switch', 'locked-sleep', 'clipboard-replaced') -and -not $attemptOutcomeObserved) { 'NoTerminalOutcomeObserved' } else { 'Observed' }
        clearRejectedAttemptObserved = if ($null -ne $auditDisposition) { $auditDisposition.clearRejectedAttemptObserved } else { [bool]($attemptOutcomeObserved -and $targetOutcome.outcome -eq 'ClearRejected') }
        interruptedAttemptObserved = if ($null -ne $auditDisposition) { $auditDisposition.interruptedAttemptObserved } else { [bool]($attemptOutcomeObserved -and $targetOutcome.outcome -eq 'Interrupted') }
        targetForceStopped = $targetWasStopped
        targetProcessKillRequested = $targetKillRequested
        targetProcessKilled = $targetWasKilled
        targetTerminationMethod = if ($targetWasStopped) { 'ForceStop' } elseif ($targetWasKilled) { 'AmKillBackgroundProcess' } else { $null }
        targetBackgroundConfirmed = $targetBackgroundConfirmed
        waitPastScheduledDeadline = [bool]$WaitPastScheduledDeadline
        scheduledDeadlineObserved = $scheduledDeadlineObserved
        sleptDuringDeadline = $sleptDuringDeadline
        secureKeyguardObservedAfterWake = $secureKeyguardObservedAfterWake
        manualUnlockTimeoutSeconds = $ManualUnlockTimeoutSeconds
        manualUnlockObserved = $manualUnlockObserved
        failureCode = $failureCode
        behaviorFailure = $behaviorFailure
        status = if ($behaviorFailure) { 'Failed (scoped clipboard behavior assertion)' } else { 'Unverified (controller or observation failure)' }
    }
} finally {
    if ($replacementInjected -and $null -eq $testCleanup) {
        try {
            $script:activeStage = 'synthetic-replacement-clipboard-cleanup'
            $testCleanup = Start-Observer -Mode 'clear-if-owned' -ExpectedToken $controlMismatchToken
            if ($testCleanup.cleanupOutcome -eq 'clear-request-submitted' -and $testCleanup.classification -eq 'absent') {
                $syntheticMarkerCleanupStatus = 'verified-absent-after-clear-request'
            } elseif ($testCleanup.cleanupOutcome -eq 'skipped-replaced-or-absent' -and $testCleanup.classification -in @('absent', 'replaced')) {
                $syntheticMarkerCleanupStatus = 'marker-replaced-after-safe-skip'
            } else {
                $syntheticMarkerCleanupStatus = 'unverified'
                $cleanupSucceeded = $false
            }
        } catch {
            $syntheticMarkerCleanupStatus = 'unverified'
            $cleanupSucceeded = $false
        }
    }
    if ($deviceSlept) {
        try {
            [void](Invoke-DeviceShell -Command @('input', 'keyevent', 'KEYCODE_WAKEUP'))
            Start-Sleep -Seconds 1
            [void](Invoke-DeviceShell -Command @('input', 'keyevent', '82'))
        } catch { $cleanupSucceeded = $false }
    }
    try {
        if ($targetWasStopped -eq $false) {
            $targetPid = Get-PackagePid -Package $TargetPackage
            if ($targetPid) {
                $stop = Invoke-DeviceShell -Command @('am', 'force-stop', $TargetPackage)
                if ($stop.ExitCode -ne 0) { $cleanupSucceeded = $false }
            }
        }
    } catch { $cleanupSucceeded = $false }
    try {
        $observerStop = Invoke-DeviceShell -Command @('am', 'force-stop', $TestPackage)
        if ($observerStop.ExitCode -ne 0) { $cleanupSucceeded = $false }
    } catch { $cleanupSucceeded = $false }
    foreach ($entry in @(
        @($TargetPackage, $targetTokenFile),
        @($TargetPackage, $targetRepeatTokenFile),
        @($TargetPackage, $targetUnconfirmedTokenFile),
        @($TargetPackage, $targetRejectTokenFile),
        @($TestPackage, $observerTokenFile),
        @($TargetPackage, $readyFile),
        @($TargetPackage, $readyFileRepeat),
        @($TargetPackage, $readyFileUnconfirmed),
        @($TargetPackage, $readyFileReject),
        @($TargetPackage, $outcomeFile),
        @($TargetPackage, $outcomeFileRepeat),
        @($TargetPackage, $outcomeFileUnconfirmed),
        @($TargetPackage, $outcomeFileReject),
        @($TestPackage, $observerResultFile)
    )) {
        try {
            if (-not (Remove-PrivateRunFile -Package $entry[0] -FileName $entry[1])) { $cleanupSucceeded = $false }
        } catch { $cleanupSucceeded = $false }
    }
    if ($null -ne $expectedToken) { $expectedToken = $null }
    if ($null -ne $expectedTokenRepeat) { $expectedTokenRepeat = $null }
    if ($null -ne $expectedTokenUnconfirmed) { $expectedTokenUnconfirmed = $null }
    if ($null -ne $expectedTokenReject) { $expectedTokenReject = $null }
    if ($null -ne $observerToken) { $observerToken = $null }
}

$record.testCleanup = $testCleanup
$record.syntheticMarkerCleanupStatus = $syntheticMarkerCleanupStatus
$written = Write-ClipboardObservationJsonArtifact -Record $record -OutputDirectory $OutputDirectory -RunId $RunId -CleanupSucceeded $cleanupSucceeded
[pscustomobject]@{ status=$written.Record.status; artifact=$written.Path; sha256=$written.Sha256 } | ConvertTo-Json -Compress
