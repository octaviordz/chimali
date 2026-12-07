param([Parameter(Mandatory=$true)][string]$Serial)
$ErrorActionPreference='Stop'; $adb=Join-Path $env:LOCALAPPDATA 'Android\Sdk\platform-tools\adb.exe'; $target='com.chimali.diagnosticrelease'; $test='com.chimali.diagnosticrelease.test'; $root='D:\temp\chimali-sec065-remediation-ebbfcd'
foreach($pkg in @($target,$test)){ $installed=& $adb -s $Serial shell pm list packages; if($installed -match "(?m)^package:$([regex]::Escape($pkg))$"){ throw "Refusing to replace installed package $pkg" } }
$failed=$false
try {
 Write-Output "Serial: $Serial"; Write-Output "Model: $(& $adb -s $Serial shell getprop ro.product.model)"; Write-Output "API: $(& $adb -s $Serial shell getprop ro.build.version.sdk)"
 & $adb -s $Serial install -r (Join-Path $root 'app/build/outputs/apk/diagnosticRelease/app-diagnosticRelease.apk'); if($LASTEXITCODE -ne 0){throw 'Diagnostic target install failed'}
 & $adb -s $Serial install -r (Join-Path $root 'app/build/outputs/apk/androidTest/diagnosticRelease/app-diagnosticRelease-androidTest.apk'); if($LASTEXITCODE -ne 0){throw 'Diagnostic test install failed'}
 $output=& $adb -s $Serial shell am instrument -w -e class 'com.chimali.CredentialCryptoProviderTest' "$test/androidx.test.runner.AndroidJUnitRunner" 2>&1 | Out-String; $instrumentExit=$LASTEXITCODE; Write-Output $output.Trim(); if($instrumentExit -ne 0 -or $output -notmatch 'OK \(3 tests?\)'){throw 'CredentialCryptoProviderTest did not report three passing tests'}
} catch { $failed=$true; Write-Error $_ } finally {
 & $adb -s $Serial uninstall $test; & $adb -s $Serial uninstall $target
 $installedAfter=& $adb -s $Serial shell pm list packages; $leftTarget=($installedAfter -split "`r?`n" | Where-Object { $_ -eq "package:$target" }); $leftTest=($installedAfter -split "`r?`n" | Where-Object { $_ -eq "package:$test" })
 Write-Output "Post-cleanup target package: $leftTarget"; Write-Output "Post-cleanup test package: $leftTest"
 if($leftTarget -or $leftTest){$failed=$true}
}
if($failed){exit 1}

