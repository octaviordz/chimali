param([Parameter(Mandatory=$true)][string]$Serial,[Parameter(Mandatory=$true)][string]$RepositoryRoot)
$ErrorActionPreference='Stop'
$adb=Join-Path $env:LOCALAPPDATA 'Android\Sdk\platform-tools\adb.exe'
$target=Join-Path $RepositoryRoot 'app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk'
$test=Join-Path $RepositoryRoot 'app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk'
$targetPackage='com.chimali.shrunk'; $testPackage='com.chimali.shrunk.test'
$failed=$false
try {
  Write-Output "Serial: $Serial"
  Write-Output "Model: $(& $adb -s $Serial shell getprop ro.product.model)"
  Write-Output "API: $(& $adb -s $Serial shell getprop ro.build.version.sdk)"
  & $adb -s $Serial install -r $target
  if($LASTEXITCODE -ne 0){throw 'Target install failed'}
  & $adb -s $Serial install -r $test
  if($LASTEXITCODE -ne 0){throw 'Instrumentation install failed'}
  $result=& $adb -s $Serial shell am instrument -w -e class 'com.chimali.navigation.AppShellWithOverlayTest' "$testPackage/androidx.test.runner.AndroidJUnitRunner" 2>&1 | Out-String
  $instrumentExit=$LASTEXITCODE
  Write-Output $result.Trim()
  if($instrumentExit -ne 0 -or $result -notmatch 'OK \(2 tests?\)'){throw 'AppShellWithOverlayTest did not report two passing tests'}
} catch {
  $failed=$true
  Write-Error $_
} finally {
  & $adb -s $Serial uninstall $testPackage
  & $adb -s $Serial uninstall $targetPackage
  $leftTarget=& $adb -s $Serial shell pm list packages $targetPackage
  $leftTest=& $adb -s $Serial shell pm list packages $testPackage
  Write-Output "Post-cleanup target packages: $leftTarget"
  Write-Output "Post-cleanup test packages: $leftTest"
  if($leftTarget -match 'package:com\.chimali\.shrunk' -or $leftTest -match 'package:com\.chimali\.shrunk\.test'){$failed=$true}
}
if($failed){exit 1}
