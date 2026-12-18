[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$runner = Join-Path $PSScriptRoot 'run-clipboard-observation.ps1'
. (Join-Path $PSScriptRoot 'clipboard-observation-classification.ps1')
Assert-ClipboardPostTerminationWaitCases
if (-not (Test-ClipboardEmptyClipboardPreflight -ExpectedRunId 'preflight-valid' -Record ([pscustomobject]@{
    observerRunId='preflight-valid';classification='absent';windowFocused=$true;deviceLocked=$false;
    cleanupOutcome='not-requested';capabilityControl='not-run';noClipboardMutation=$true
}))) {
    throw 'An absent, focused and unlocked clipboard preflight must be accepted.'
}
foreach ($invalidPreflight in @(
    [pscustomobject]@{observerRunId='preflight-valid';classification='marker-match';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='not-run';noClipboardMutation=$true},
    [pscustomobject]@{observerRunId='preflight-valid';classification='inaccessible';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='not-run';noClipboardMutation=$true},
    [pscustomobject]@{observerRunId='preflight-valid';classification='absent';windowFocused=$false;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='not-run';noClipboardMutation=$true},
    [pscustomobject]@{observerRunId='preflight-valid';classification='absent';windowFocused=$true;deviceLocked=$true;cleanupOutcome='not-requested';capabilityControl='not-run';noClipboardMutation=$true},
    [pscustomobject]@{observerRunId='other-run';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='not-run';noClipboardMutation=$true},
    [pscustomobject]@{observerRunId='preflight-valid';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='clear-request-submitted';capabilityControl='not-run';noClipboardMutation=$false},
    [pscustomobject]@{observerRunId='preflight-valid';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='passed';noClipboardMutation=$false},
    [pscustomobject]@{observerRunId='preflight-valid';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';noClipboardMutation=$true},
    $null
)) {
    if (Test-ClipboardEmptyClipboardPreflight -ExpectedRunId 'preflight-valid' -Record $invalidPreflight) {
        throw 'Non-empty, inaccessible, unfocused, locked, cross-run, mutating, or incomplete preflight evidence must fail closed.'
    }
}
'PASS Empty-clipboard preflight fails closed without requiring clipboard mutation'
if ((Get-ClipboardExecutionMode -SyntheticInput $true) -ne 'simulated' -or
    (Get-ClipboardExecutionMode -SyntheticInput $false) -ne 'device') { throw 'Clipboard execution mode classification failed.' }
if ((Get-ClipboardDeviceKind -Fingerprint 'Android/sdk_slim_x86_64/emu64x:userdebug/test-keys' -Model 'Android ATD built for x86_64' -Characteristics 'emulator' -Hardware 'ranchu') -ne 'emulator') {
    throw 'Android ATD device-kind classification failed.'
}
if ((Get-ClipboardDeviceKind -Fingerprint 'xiaomi/jasmine/jasmine_sprout:10/build:user/release-keys' -Model 'Mi A2' -Characteristics 'nosdcard' -Hardware 'qcom') -ne 'physical-device') {
    throw 'Physical Android device-kind classification failed.'
}
if ((Get-ClipboardDeviceKind -Fingerprint 'unknown' -Model '' -Characteristics '' -Hardware '') -ne 'unknown') {
    throw 'Unknown device identity must fail closed.'
}
$baseObserverArgs = @(New-ClipboardObserverLaunchArguments -Component 'com.example.test/com.example.Observer' -RunId 'run-id' -Mode 'control-match' -ExpectedToken $null)
if ($baseObserverArgs -contains 'com.chimali.security.extra.EXPECTED_TOKEN') { throw 'Optional observer token must be omitted when absent.' }
$ownedCleanupArgs = @(New-ClipboardObserverLaunchArguments -Component 'com.example.test/com.example.Observer' -RunId 'run-id' -Mode 'clear-if-owned' -ExpectedToken 'synthetic-control-token')
if ($ownedCleanupArgs[-2] -ne 'com.chimali.security.extra.EXPECTED_TOKEN' -or $ownedCleanupArgs[-1] -ne 'synthetic-control-token') {
    throw 'Ownership-checked observer cleanup must append a complete expected-token argument pair.'
}
if ((Get-ClipboardObservationCaseStatus -Case 'process-death' -Outcome $null -Observation 'marker-match' -AttemptObserved $false) -ne 'Unverified (force-stop; no terminal cleanup outcome observed)') {
    throw 'Force-stop without a terminal target outcome must remain Unverified.'
}
$testRoot = Join-Path ([IO.Path]::GetTempPath()) ('clipboard-controller-' + [guid]::NewGuid().ToString('N'))
[void](New-Item -ItemType Directory -Path $testRoot -Force)
try {
    $cases = @(
        @{ Name='repeat-rejected'; Case='repeat-copy'; Outcome='ClearRejected'; Clip='marker-match'; Failure=$null; Cleanup=$true; Pred='Superseded'; Expected='Observed' },
        @{ Name='replacement-background-ownership-unavailable'; Case='clipboard-replaced'; Outcome='SkippedOwnershipUnavailable'; Clip='replaced'; TestCleanupOutcome='clear-request-submitted'; CleanupClip='absent'; CleanupStatus='verified-absent-after-clear-request'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Passed' },
        @{ Name='replacement-no-terminal-outcome'; Case='clipboard-replaced'; Outcome='NoTerminalOutcomeObserved'; Clip='replaced'; Failure=$null; Cleanup=$true; Pred=$null; AttemptObserved=$false; ExpectedTiming='unverified'; Expected='Unverified' },
        @{ Name='replacement-changed-before-observer-cleanup'; Case='clipboard-replaced'; Outcome='SkippedOwnershipUnavailable'; Clip='replaced'; TestCleanupOutcome='skipped-replaced-or-absent'; CleanupClip='replaced'; CleanupStatus='marker-replaced-after-safe-skip'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Passed' },
        @{ Name='repeat-interrupted'; Case='repeat-copy'; Outcome='Interrupted'; Clip='marker-match'; Failure=$null; Cleanup=$true; Pred='Superseded'; Expected='Observed' },
        @{ Name='clear-absent'; Case='scheduled-attempt'; Outcome='ClearRequestSubmitted'; Clip='absent'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Passed' },
        @{ Name='clear-marker-retained'; Case='repeat-copy'; Outcome='ClearRequestSubmitted'; Clip='marker-match'; Failure=$null; Cleanup=$true; Pred='Superseded'; Expected='Failed' },
        @{ Name='predecessor-mismatch'; Case='repeat-copy'; Outcome='ClearRequestSubmitted'; Clip='absent'; Failure=$null; Cleanup=$true; Pred='ClearRequestSubmitted'; Expected='Failed' },
        @{ Name='predecessor-missing'; Case='repeat-copy'; Outcome='ClearRequestSubmitted'; Clip='absent'; Failure=$null; Cleanup=$true; Pred=$null; ReadFailure='PrivateReceiptUnavailable'; Expected='Unverified' },
        @{ Name='predecessor-unreadable'; Case='repeat-copy'; Outcome='ClearRequestSubmitted'; Clip='absent'; Failure=$null; Cleanup=$true; Pred=$null; ReadFailure='PrivateReceiptUnreadable'; Expected='Unverified' },
        @{ Name='observer-unavailable'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip=$null; Failure='ObserverResultUnavailable'; Cleanup=$true; Pred=$null; Expected='Unverified' },
        @{ Name='process-isolation'; Case='scheduled-attempt'; Outcome='ClearRequestSubmitted'; Clip='absent'; Failure='ProcessIsolationFailed'; Cleanup=$true; Pred=$null; Expected='Unverified' },
        @{ Name='cleanup-failure'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; Failure=$null; Cleanup=$false; Pred=$null; Expected='Unverified' }
        ,@{ Name='marker-cleanup-submitted'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupOutcome='clear-request-submitted'; CleanupClip='absent'; CleanupStatus='verified-absent-after-clear-request'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed' }
        ,@{ Name='marker-cleanup-unavailable'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupOutcome='skipped-ownership-unavailable'; CleanupClip='inaccessible'; CleanupStatus='unverified'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed' }
        ,@{ Name='marker-cleanup-rejected'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupOutcome='skipped-ownership-unavailable'; CleanupClip='marker-match'; CleanupStatus='marker-still-present'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed' }
        ,@{ Name='marker-cleanup-replaced'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupOutcome='skipped-replaced-or-absent'; CleanupClip='replaced'; CleanupStatus='marker-replaced-after-safe-skip'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed' }
        ,@{ Name='marker-cleanup-unknown-outcome'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupOutcome='future-outcome'; CleanupClip='absent'; CleanupStatus='unverified'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed' }
        ,@{ Name='marker-cleanup-inconsistent-outcome'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupOutcome='skipped-replaced-or-absent'; CleanupClip='marker-match'; CleanupStatus='unverified'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed' }
        ,@{ Name='marker-cleanup-observer-failure'; Case='scheduled-attempt'; Outcome='ClearRejected'; Clip='marker-match'; TestCleanupFailureCode='ObserverResultUnavailable'; CleanupStatus='unverified'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Unverified' }
        ,@{ Name='process-termination-confirmed'; Case='process-termination'; Outcome='Interrupted'; Clip='marker-match'; TestCleanupOutcome='clear-request-submitted'; CleanupClip='absent'; CleanupStatus='verified-absent-after-clear-request'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed'; ExpectedStatus='Observed (ordinary process terminated; clipboard independently observed as marker-match before scheduled deadline)'; ExpectedTiming='unavailable'; TargetBackgroundConfirmed=$true; TargetPidAfterKill=$null }
        ,@{ Name='process-termination-after-deadline-marker-retained'; Case='process-termination'; Outcome='Interrupted'; Clip='marker-match'; TestCleanupOutcome='clear-request-submitted'; CleanupClip='absent'; CleanupStatus='verified-absent-after-clear-request'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Observed'; ExpectedStatus='Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)'; ExpectedTiming='Verified'; ObserverElapsedMs=31001; WaitPastScheduledDeadline=$true; RequireEmptyClipboardPreflight=$true; ExpectedDeadlineObserved=$true; TargetBackgroundConfirmed=$true; TargetPidAfterKill=$null }
        ,@{ Name='process-termination-before-deadline'; Case='process-termination'; Outcome='Interrupted'; Clip='marker-match'; TestCleanupOutcome='clear-request-submitted'; CleanupClip='absent'; CleanupStatus='verified-absent-after-clear-request'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Unverified'; ExpectedStatus='Unverified (scheduled cleanup deadline not reached at observation)'; ExpectedTiming='Unavailable'; ObserverElapsedMs=30000; WaitPastScheduledDeadline=$true; ExpectedDeadlineObserved=$false; TargetBackgroundConfirmed=$true; TargetPidAfterKill=$null }
        ,@{ Name='process-termination-unconfirmed'; Case='process-termination'; Outcome='Interrupted'; Clip='marker-match'; Failure=$null; Cleanup=$true; Pred=$null; Expected='Unverified'; TargetBackgroundConfirmed=$true; TargetPidAfterKill=1234 }
        ,@{ Name='process-death-after-deadline-marker-retained'; Case='process-death'; Outcome=$null; Clip='marker-match'; Failure=$null; Cleanup=$true; Pred=$null; AttemptObserved=$false; Expected='Unverified'; ExpectedStatus='Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match)'; ExpectedTiming='Verified'; ObserverElapsedMs=31002; WaitPastScheduledDeadline=$true; RequireEmptyClipboardPreflight=$true; ExpectedDeadlineObserved=$true; TargetPidAfterKill=$null }
        ,@{ Name='preflight-mutation-rejected'; Case='process-termination'; Outcome=$null; Clip=$null; Failure=$null; Cleanup=$true; Pred=$null; WaitPastScheduledDeadline=$true; RequireEmptyClipboardPreflight=$true; ExpectedPreflightFailureCode='ObserverPreflightFailed'; ExpectedNoClipboardMutation=$false; PreflightRecord=[ordered]@{runId='preflight-mutation-rejected';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='clear-request-submitted';capabilityControl='not-run'} }
        ,@{ Name='preflight-control-rejected'; Case='process-termination'; Outcome=$null; Clip=$null; Failure=$null; Cleanup=$true; Pred=$null; WaitPastScheduledDeadline=$true; RequireEmptyClipboardPreflight=$true; ExpectedPreflightFailureCode='ObserverPreflightFailed'; ExpectedNoClipboardMutation=$false; PreflightRecord=[ordered]@{runId='preflight-control-rejected';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='passed'} }
        ,@{ Name='preflight-cross-run-rejected'; Case='process-termination'; Outcome=$null; Clip=$null; Failure=$null; Cleanup=$true; Pred=$null; WaitPastScheduledDeadline=$true; RequireEmptyClipboardPreflight=$true; ExpectedPreflightFailureCode='ObserverPreflightFailed'; ExpectedNoClipboardMutation=$true; PreflightRecord=[ordered]@{runId='stale-run';classification='absent';windowFocused=$true;deviceLocked=$false;cleanupOutcome='not-requested';capabilityControl='not-run'} }
        ,@{ Name='preflight-incomplete-rejected'; Case='process-termination'; Outcome=$null; Clip=$null; Failure=$null; Cleanup=$true; Pred=$null; WaitPastScheduledDeadline=$true; RequireEmptyClipboardPreflight=$true; ExpectedPreflightFailureCode='ObserverPreflightFailed'; ExpectedNoClipboardMutation=$false; PreflightRecord=[ordered]@{runId='preflight-incomplete-rejected';classification='absent';windowFocused=$true;deviceLocked=$false;capabilityControl='not-run'} }
    )
    foreach ($case in $cases) {
        $gen = if ($case.Case -eq 'repeat-copy') { 11 } else { 10 }
        $ready = [ordered]@{ runId=$case.Name; generation=10; scheduledElapsedMs=30000; publication='MetadataConfirmed'; targetWindowFocused=$true; copyCallStartedElapsedMs=1; publicationElapsedMs=0; copyCallReturnedElapsedMs=2 }
        $ready.publicationElapsedMs=1; $ready.scheduledElapsedMs=30001
        $readyRepeat = if ($case.Case -eq 'repeat-copy') { [ordered]@{ runId=$case.Name; generation=11; scheduledElapsedMs=30001; publication='MetadataConfirmed'; copyCallStartedElapsedMs=1; publicationElapsedMs=1; copyCallReturnedElapsedMs=2 } } else { $null }
        $receipt = [ordered]@{ runId=$case.Name; generation=$gen; scheduledElapsedMs=30001; callbackElapsedMs=30002; ownershipCheckElapsedMs=30003; clearAttemptElapsedMs=if ($case.Outcome -in @('ClearRequestSubmitted','ClearRejected')) {30004} else {$null}; terminalStatusElapsedMs=30005; outcome=$case.Outcome; cleanupStatus='terminal'; cleanupDetail='synthetic' }
        if ($case.Name -eq 'replacement-no-terminal-outcome') { $receipt = $null }
        if ($case.Name -in @('predecessor-missing','predecessor-unreadable')) { $receipt.callbackElapsedMs = 2 }
        $predecessor = if ($case.Pred) { [ordered]@{ runId=$case.Name; generation=10; scheduledElapsedMs=30001; outcome=$case.Pred } } else { $null }
        $observerElapsedMs = if ($case.ContainsKey('ObserverElapsedMs')) { [long]$case.ObserverElapsedMs } elseif ($case.Case -eq 'process-termination') { 3660L } else { 31000L }
        $observer = if ($case.Clip) { [ordered]@{ runId=$case.Name; classification=$case.Clip; elapsedRealtimeMs=$observerElapsedMs; observedElapsedMs=$observerElapsedMs; capabilityControl='not-run'; cleanupOutcome='not-requested'; observerPid=4231 } } else { $null }
        $preflightRecord = if ($case.RequireEmptyClipboardPreflight) {
            if ($case.ContainsKey('PreflightRecord')) { $case.PreflightRecord } else {
                [ordered]@{ runId=$case.Name; classification='absent'; elapsedRealtimeMs=10; sensitiveFlag=$false; sensitiveFlagPresent=$false; ownershipTokenPresent=$false; windowFocused=$true; deviceLocked=$false; capabilityControl='not-run'; cleanupOutcome='not-requested' }
            }
        } else { $null }
        $cleanupRecord = if ($case.TestCleanupOutcome) { [ordered]@{runId=$case.Name; classification=$case.CleanupClip; cleanupOutcome=$case.TestCleanupOutcome; observerPid=4231} } else { [ordered]@{runId=$case.Name; classification=$case.Clip; cleanupOutcome='skipped-ownership-unavailable'; observerPid=4231} }
        $attemptObserved = if ($case.ContainsKey('AttemptObserved')) { [bool]$case.AttemptObserved } else { $true }
        $input = [ordered]@{ RunId=$case.Name; Case=$case.Case; TargetReady=$ready; TargetReadyRepeat=$readyRepeat; TargetReceipt=$receipt; PredecessorReceipt=$predecessor; PredecessorReadFailure=$case.ReadFailure; ObserverRecord=$observer; PreflightRecord=$preflightRecord; TestCleanupRecord=$cleanupRecord; TestCleanupFailureCode=$case.TestCleanupFailureCode; InjectedFailureCode=$case.Failure; TargetBackgroundConfirmed=$case.TargetBackgroundConfirmed; TargetPidAfterKill=$case.TargetPidAfterKill; AttemptObserved=$attemptObserved; CleanupSucceeded=$case.Cleanup; ControlSensitiveFlag=$true }
        $inputPath = Join-Path $testRoot ($case.Name + '.input.json')
        $outputDir = Join-Path $testRoot $case.Name
        [IO.File]::WriteAllText($inputPath,($input|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
        $resultText = & pwsh -NoProfile -File $runner -Serial synthetic -TargetPackage com.chimali.synthetic -TestPackage com.chimali.syntheticobserver -ObserverActivity com.chimali.security.ClipboardObserverActivity -RunId $case.Name -Case $case.Case -OutputDirectory $outputDir -SyntheticInputPath $inputPath -WaitPastScheduledDeadline:$([bool]$case.WaitPastScheduledDeadline) -RequireEmptyClipboardPreflight:$([bool]$case.RequireEmptyClipboardPreflight)
        if ($LASTEXITCODE -ne 0) { throw "Controller runner failed for $($case.Name): $resultText" }
        $result = $resultText | ConvertFrom-Json
        $record = Get-Content -LiteralPath $result.artifact -Raw | ConvertFrom-Json
        $expectedMode = 'simulated'
        if ($record.executionMode -ne $expectedMode) { throw "Execution mode mismatch for $($case.Name): $($record.executionMode)" }
        if ($case.ExpectedPreflightFailureCode) {
            if ($record.failedAt -ne 'empty-clipboard-preflight' -or $record.failureCode -ne $case.ExpectedPreflightFailureCode -or
                -not $record.emptyClipboardPreflight -or $record.emptyClipboardPreflight.noClipboardMutation -ne [bool]$case.ExpectedNoClipboardMutation) {
                throw "Invalid empty-clipboard preflight did not fail closed with an accurate receipt for $($case.Name)."
            }
            "PASS rejected invalid empty-clipboard preflight ($($case.Name))"
            continue
        }
        if ($case.RequireEmptyClipboardPreflight) {
            if ($record.emptyClipboardPreflight.runId -ne $case.Name -or $record.emptyClipboardPreflight.observerRunId -ne $case.Name -or -not $record.emptyClipboardPreflight.noClipboardMutation -or
                $record.emptyClipboardPreflight.cleanupOutcome -ne 'not-requested' -or $record.emptyClipboardPreflight.capabilityControl -ne 'not-run') {
                throw "Empty-clipboard preflight receipt is missing or inconsistent for $($case.Name)."
            }
        } elseif ($null -ne $record.emptyClipboardPreflight) {
            throw "Unexpected empty-clipboard preflight receipt for $($case.Name)."
        }
        if ($case.CleanupStatus -and $record.syntheticMarkerCleanupStatus -ne $case.CleanupStatus) { throw "Synthetic marker cleanup mismatch for $($case.Name): $($record.syntheticMarkerCleanupStatus)" }
        $expectedStatus = switch ($case.Name) {
            'replacement-background-ownership-unavailable' { 'Passed (replacement independently observed; automatic cleanup safely skipped because ownership was unavailable)' }
            'replacement-no-terminal-outcome' { 'Unverified (cleanup execution timing is incomplete; Unverified (clipboard replacement; no cleanup outcome observed))' }
            'replacement-changed-before-observer-cleanup' { 'Passed (replacement independently observed; automatic cleanup safely skipped because ownership was unavailable)' }
            'repeat-rejected' { 'Observed (automatic clear rejected; clipboard independently observed as marker-match)' }
            'repeat-interrupted' { 'Observed (scheduled cleanup interrupted; clipboard independently observed as marker-match)' }
            'clear-absent' { 'Passed (scheduled cleanup request observed; clipboard independently observed as absent)' }
            'clear-marker-retained' { 'Failed (scoped clipboard behavior assertion)' }
            'predecessor-mismatch' { 'Failed (scoped clipboard behavior assertion)' }
            'cleanup-failure' { 'Unverified (synthetic cleanup failed)' }
            'marker-cleanup-observer-failure' { 'Unverified (controller or observation failure)'; break }
            'process-termination-confirmed' { 'Observed (ordinary process terminated; clipboard independently observed as marker-match before scheduled deadline)' }
            'process-termination-after-deadline-marker-retained' { 'Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)' }
            'process-termination-before-deadline' { 'Unverified (scheduled cleanup deadline not reached at observation)' }
            'process-termination-unconfirmed' { 'Unverified (controller or observation failure)' }
            'process-death-after-deadline-marker-retained' { 'Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match)' }
            { $_ -like 'marker-cleanup-*' } { 'Observed (automatic clear rejected; clipboard independently observed as marker-match)'; break }
            default { 'Unverified (controller or observation failure)' }
        }
        $expectedFailure = switch ($case.Name) {
            'clear-marker-retained' { 'ScopedClipboardBehaviorFailure' }
            'predecessor-mismatch' { 'ScopedClipboardBehaviorFailure' }
            'predecessor-missing' { 'PredecessorReceiptUnavailable' }
            'predecessor-unreadable' { 'PredecessorReceiptUnavailable' }
            'cleanup-failure' { 'SyntheticCleanupFailed' }
            'marker-cleanup-observer-failure' { 'ObserverResultUnavailable' }
            'process-termination-unconfirmed' { 'TargetProcessTerminationFailed' }
            default { $case.Failure }
        }
        $expectedBehavior = $case.Name -in @('clear-marker-retained','predecessor-mismatch')
        $expectedTiming = if ($case.ExpectedTiming) { $case.ExpectedTiming } elseif ($case.Name -in @('predecessor-mismatch','predecessor-missing','predecessor-unreadable') -or $case.Case -eq 'process-termination') { 'unavailable' } else { 'Verified' }
        if ($record.status -ne $expectedStatus -or $record.failureCode -ne $expectedFailure -or
            $record.behaviorFailure -ne $expectedBehavior -or $record.timingVerification -ne $expectedTiming) {
            throw "Disposition mismatch for $($case.Name): $($record | ConvertTo-Json -Compress -Depth 8)"
        }
        $terminationCase = $case.Case -eq 'process-termination'
        $noTerminalReceiptCase = $case.Case -eq 'process-death' -or $case.Name -eq 'replacement-no-terminal-outcome'
        if (-not $terminationCase -and -not $noTerminalReceiptCase -and ($record.targetOutcome | ConvertTo-Json -Compress -Depth 8) -ne ($receipt | ConvertTo-Json -Compress -Depth 8)) { throw "Candidate receipt changed for $($case.Name)" }
        if (($record.supersededOutcome | ConvertTo-Json -Compress -Depth 8) -ne ($predecessor | ConvertTo-Json -Compress -Depth 8)) { throw "Predecessor receipt changed for $($case.Name)" }
        if ($case.Name -notin @('predecessor-mismatch','predecessor-missing','predecessor-unreadable','observer-unavailable','process-termination-unconfirmed') -and
            ($record.observation | ConvertTo-Json -Compress -Depth 8) -ne ($observer | ConvertTo-Json -Compress -Depth 8)) { throw "Observer record changed for $($case.Name)" }
        $early = $case.Name -in @('predecessor-mismatch','predecessor-missing','predecessor-unreadable','observer-unavailable','process-termination-unconfirmed')
        if ($record.status -notlike "$($case.Expected)*" -or (-not $terminationCase -and -not $noTerminalReceiptCase -and ($record.targetOutcome.generation -ne $gen -or $record.targetOutcome.runId -ne $case.Name)) -or ($record.observation.classification -ne $(if ($early) {$null} else {$case.Clip})) -or $record.cleanupSucceeded -ne $case.Cleanup) { throw "Bad emitted JSON for $($case.Name): $($record.status)" }
        if ($record.status -ne $expectedStatus) { throw "Exact disposition mismatch for $($case.Name): $($record.status)" }
        if ($case.Case -in @('process-death', 'process-termination') -and $case.WaitPastScheduledDeadline -and
            ($record.waitPastScheduledDeadline -ne [bool]$case.WaitPastScheduledDeadline -or
                $record.scheduledDeadlineObserved -ne [bool]$case.ExpectedDeadlineObserved)) {
            throw "Scheduled-deadline provenance mismatch for $($case.Name)."
        }
        if ($case.Failure -and $record.failureCode -ne $case.Failure) { throw "Failure code lost for $($case.Name)" }
        if ($case.Case -eq 'process-termination') {
            $expectedKilled = $case.Name -ne 'process-termination-unconfirmed'
            if ($record.targetBackgroundConfirmed -ne $true -or $record.targetProcessKillRequested -ne $true -or
                $record.targetProcessKilled -ne $expectedKilled -or $record.targetForceStopped -ne $false) {
                throw "Ordinary process termination provenance mismatch for $($case.Name)."
            }
        }
        if ($case.Case -eq 'process-death' -and
            ($record.targetForceStopped -ne $true -or $record.targetTerminationMethod -ne 'ForceStop' -or
                $record.targetProcessKilled -ne $false -or $record.timingVerification -ne 'Verified')) {
            throw "Force-stop post-deadline observation provenance mismatch for $($case.Name)."
        }
        if ($case.Name -eq 'predecessor-mismatch' -and ($record.failureCode -ne 'ScopedClipboardBehaviorFailure' -or $record.behaviorFailure -ne $true -or $record.timingVerification -ne 'unavailable')) { throw 'Predecessor mismatch disposition lost.' }
        if ($case.Name -in @('predecessor-missing','predecessor-unreadable') -and ($record.failureCode -ne 'PredecessorReceiptUnavailable' -or $record.behaviorFailure -ne $false -or $record.timingVerification -ne 'unavailable')) { throw 'Unavailable predecessor disposition lost.' }
        "PASS $($case.Name): $($record.status)"
    }
    $negative = & pwsh -NoProfile -File $runner -Serial synthetic -TargetPackage com.chimali.synthetic -TestPackage com.chimali.syntheticobserver -ObserverActivity com.chimali.security.ClipboardObserverActivity -RunId process-termination-option-rejected -Case scheduled-attempt -OutputDirectory (Join-Path $testRoot 'invalid-wait-option') -SyntheticInputPath $inputPath -WaitPastScheduledDeadline 2>&1
    if ($LASTEXITCODE -eq 0 -or ($negative -join "`n") -notmatch 'valid only for process-death or process-termination cases') {
        throw 'Scheduled-deadline wait option was not rejected for a different case.'
    }
    'PASS WaitPastScheduledDeadline rejected for non-termination case'
    foreach ($badSensitiveFlag in @($false, $null)) {
        $negativeInputPath = Join-Path $testRoot ('missing-control-sensitive-flag-' + [guid]::NewGuid().ToString('N') + '.json')
        $negativeInput = [ordered]@{
            RunId='sensitive-flag-negative'; Case='scheduled-attempt'
            TargetReady=[ordered]@{runId='sensitive-flag-negative';generation=10;scheduledElapsedMs=30001;publication='MetadataConfirmed';targetWindowFocused=$true;copyCallStartedElapsedMs=1;publicationElapsedMs=1;copyCallReturnedElapsedMs=2}
            TargetReceipt=$null;PredecessorReceipt=$null;ObserverRecord=$null;TestCleanupRecord=$null
            CleanupSucceeded=$true;ControlSensitiveFlag=$badSensitiveFlag
        }
        if ($null -eq $badSensitiveFlag) { $negativeInput.Remove('ControlSensitiveFlag') }
        [IO.File]::WriteAllText($negativeInputPath,($negativeInput|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
        $negative = & pwsh -NoProfile -File $runner -Serial synthetic -TargetPackage com.chimali.synthetic -TestPackage com.chimali.syntheticobserver -ObserverActivity com.chimali.security.ClipboardObserverActivity -RunId sensitive-flag-negative -Case scheduled-attempt -OutputDirectory (Join-Path $testRoot ('negative-sensitive-flag-' + [guid]::NewGuid().ToString('N'))) -SyntheticInputPath $negativeInputPath
        if ($LASTEXITCODE -ne 0) { throw "Negative observer-control run did not produce a classified record: $negative" }
        $negativeResult = $negative | ConvertFrom-Json
        $negativeRecord = Get-Content -LiteralPath $negativeResult.artifact -Raw | ConvertFrom-Json
        if ($negativeRecord.failureCode -ne 'ObserverPositiveControlFailed' -or $negativeRecord.status -notlike 'Unverified*') {
            throw "Observer control accepted an absent or false EXTRA_IS_SENSITIVE flag ($badSensitiveFlag)."
        }
    }
    'PASS Observer controls reject absent or false EXTRA_IS_SENSITIVE'
} finally { Remove-Item -LiteralPath $testRoot -Recurse -Force }
