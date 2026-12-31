<#
.SYNOPSIS
    Test harness for coverage policy, schema, floor, inventory, and lifecycle fixtures.
.DESCRIPTION
    Runs deterministic JSON fixtures under tools/coverage/fixtures/ using PowerShell 7
    and built-in .NET XML/JSON/BigInteger types without external dependencies.
#>
[CmdletBinding()]
param(
    [string]$FixturePattern = "*.json",
    [string]$SpecificCase = $null,
    [switch]$IncludeRuntimeFixtures,
    [string]$CurrentSchemaBundle,
    [string]$FixtureRoot
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$CommonPath = Join-Path $ScriptDir "coverage-common.ps1"

if (-not (Test-Path $CommonPath)) {
    Write-Error "Shared utility script not found: $CommonPath"
    exit 3
}

. $CommonPath

$plainPackageBytes = [Text.UTF8Encoding]::new($false, $true).GetBytes("package com.example.plain`nclass Sample")
if ((Get-SourcePackageNameFromBytes -Bytes $plainPackageBytes) -cne 'com/example/plain') {
    throw 'Plain UTF-8 source package control did not parse'
}
$bomPayload = [Text.UTF8Encoding]::new($false, $true).GetBytes("package com.example.bom`nclass Sample")
$bomPackageBytes = [byte[]](@([byte]0xEF, [byte]0xBB, [byte]0xBF) + $bomPayload)
if (($bomPackageBytes[0..2] | ForEach-Object { $_.ToString('X2') }) -join '' -cne 'EFBBBF') {
    throw 'BOM fixture bytes do not begin with EF BB BF'
}
if ((Get-SourcePackageNameFromBytes -Bytes $bomPackageBytes) -cne 'com/example/bom') {
    throw 'UTF-8 BOM must not hide a valid source package declaration'
}
$packageLexerFixtures = @(
    @{ Name='block comment before real declaration'; Text="/*`npackage fake`n*/`npackage real.name`nclass Sample"; Expected='real/name' },
    @{ Name='nested comments and quoted package text'; Text="/* outer /* package fake */ end */`nval text = `"package fake.string`"`npackage real.name`nclass Sample"; Expected='real/name' },
    @{ Name='Kotlin raw string package text'; Text='val raw = """package fake.raw"""' + "`npackage real.name`nclass Sample"; Expected='real/name' },
    @{ Name='line comment before real declaration'; Text="// package fake`npackage real.name;`nclass Sample"; Expected='real/name' }
)
foreach ($fixture in $packageLexerFixtures) {
    $fixtureBytes = [Text.UTF8Encoding]::new($false, $true).GetBytes($fixture.Text)
    if ((Get-SourcePackageNameFromBytes -Bytes $fixtureBytes) -cne $fixture.Expected) {
        throw "Source package lexer fixture '$($fixture.Name)' did not select the actual declaration"
    }
}
$commentOnlyPackageBytes = [Text.UTF8Encoding]::new($false, $true).GetBytes("/* package expected.name */`npackage actual.name`nclass Sample")
if ((Get-SourcePackageNameFromBytes -Bytes $commentOnlyPackageBytes) -cne 'actual/name') {
    throw 'A package name present only in a comment was treated as the source declaration'
}
foreach ($badSource in @("/* unterminated`npackage demo", 'package bad-name', "package demo`nval broken = `"unterminated")) {
    $badBytes = [Text.UTF8Encoding]::new($false, $true).GetBytes($badSource)
    $rejected = $false
    try { [void](Get-SourcePackageNameFromBytes -Bytes $badBytes) } catch { $rejected = $true }
    if (-not $rejected) { throw 'Malformed source syntax did not fail closed' }
}
$invalidUtf8Source = [byte[]]@(0x70, 0x61, 0x63, 0x6B, 0x61, 0x67, 0x65, 0x20, 0x64, 0x65, 0x6D, 0x6F, 0x0A, 0xFF)
$invalidUtf8Rejected = $false
try { [void](Get-SourcePackageNameFromBytes -Bytes $invalidUtf8Source) } catch { $invalidUtf8Rejected = $true }
if (-not $invalidUtf8Rejected) { throw 'Invalid UTF-8 source bytes did not fail closed' }

function Add-TestClassfileU2 {
    param([System.Collections.Generic.List[byte]]$Buffer, [int]$Value)
    $Buffer.Add([byte](($Value -shr 8) -band 255)); $Buffer.Add([byte]($Value -band 255))
}

function New-TestClassfileWithSource {
    param([string]$InternalName, [string]$SourceFileName)
    $buffer = [System.Collections.Generic.List[byte]]::new()
    $buffer.AddRange([Convert]::FromHexString('CAFEBABE00000034'))
    $pool = [System.Collections.Generic.List[byte]]::new()
    $addUtf8 = {
        param([string]$Value)
        $encoded = [System.Text.Encoding]::UTF8.GetBytes($Value)
        $pool.Add(1); Add-TestClassfileU2 -Buffer $pool -Value $encoded.Length; $pool.AddRange($encoded)
    }
    $addClass = {
        param([int]$NameIndex)
        $pool.Add(7); Add-TestClassfileU2 -Buffer $pool -Value $NameIndex
    }
    & $addUtf8 $InternalName; & $addClass 1
    & $addUtf8 'java/lang/Object'; & $addClass 3
    & $addUtf8 'SourceFile'; & $addUtf8 $SourceFileName
    Add-TestClassfileU2 -Buffer $buffer -Value 7; $buffer.AddRange($pool.ToArray())
    Add-TestClassfileU2 -Buffer $buffer -Value 0x0021
    Add-TestClassfileU2 -Buffer $buffer -Value 2; Add-TestClassfileU2 -Buffer $buffer -Value 4
    Add-TestClassfileU2 -Buffer $buffer -Value 0; Add-TestClassfileU2 -Buffer $buffer -Value 0
    Add-TestClassfileU2 -Buffer $buffer -Value 0; Add-TestClassfileU2 -Buffer $buffer -Value 1
    Add-TestClassfileU2 -Buffer $buffer -Value 5; $buffer.AddRange([Convert]::FromHexString('000000020006'))
    return ,$buffer.ToArray()
}

function New-TestClassfileWithEnclosingOwner {
    param([string]$InternalName = 'demo/Outer$1', [string]$EnclosingInternalName = 'demo/Outer')
    $buffer = [System.Collections.Generic.List[byte]]::new()
    $buffer.AddRange([Convert]::FromHexString('CAFEBABE00000034'))
    $pool = [System.Collections.Generic.List[byte]]::new()
    $addUtf8 = { param([string]$Value); $encoded=[Text.Encoding]::UTF8.GetBytes($Value);$pool.Add(1);Add-TestClassfileU2 -Buffer $pool -Value $encoded.Length;$pool.AddRange($encoded) }
    $addClass = { param([int]$NameIndex);$pool.Add(7);Add-TestClassfileU2 -Buffer $pool -Value $NameIndex }
    & $addUtf8 $InternalName; & $addClass 1
    & $addUtf8 'java/lang/Object'; & $addClass 3
    & $addUtf8 $EnclosingInternalName; & $addClass 5
    & $addUtf8 'EnclosingMethod'
    Add-TestClassfileU2 -Buffer $buffer -Value 8; $buffer.AddRange($pool.ToArray())
    Add-TestClassfileU2 -Buffer $buffer -Value 0x0021
    Add-TestClassfileU2 -Buffer $buffer -Value 2; Add-TestClassfileU2 -Buffer $buffer -Value 4
    Add-TestClassfileU2 -Buffer $buffer -Value 0; Add-TestClassfileU2 -Buffer $buffer -Value 0
    Add-TestClassfileU2 -Buffer $buffer -Value 0; Add-TestClassfileU2 -Buffer $buffer -Value 1
    Add-TestClassfileU2 -Buffer $buffer -Value 7; $buffer.AddRange([Convert]::FromHexString('0000000400060000'))
    return ,$buffer.ToArray()
}

$enclosingTestMetadata = Get-ClassFileOriginMetadataFromBytes -Bytes (New-TestClassfileWithEnclosingOwner)
if ($enclosingTestMetadata.class_id -cne 'demo/Outer$1.class' -or $enclosingTestMetadata.enclosing_class_id -cne 'demo/Outer.class') {
    throw "JVM EnclosingMethod origin parsing failed: $($enclosingTestMetadata | ConvertTo-Json -Compress)"
}

$sourceFixtureContents = @{
    'build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/kotlin/demo/Outcome.kt' = [System.Text.Encoding]::UTF8.GetBytes("package demo`nfun outcome() = Unit`n")
    'build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/kotlin/other/Outcome.kt' = [System.Text.Encoding]::UTF8.GetBytes("package other`nfun outcome() = Unit`n")
    'build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/commonMain/kotlin/demo/Outcome.kt' = [System.Text.Encoding]::UTF8.GetBytes("package demo`nexpect fun outcome(): Unit`n")
    'build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/java/demo/package-info.java' = [System.Text.Encoding]::UTF8.GetBytes("package demo;`n")
}

# Report-input provenance fixtures exercise denominator identity end to end: duplicate,
# missing, byte-altered, and counter-mismatched class inputs must fail closed.
function Write-ReportInputFixture {
    param([Parameter(Mandatory = $true)][string]$Root, [Parameter(Mandatory = $true)]$InputDocument, [Parameter(Mandatory = $true)]$Inventory, [switch]$BindFixtureBytes, [hashtable]$EnclosingOwnerOverrides = @{})
    Add-Type -AssemblyName System.IO.Compression
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $contentsByPath = @{
        'build/reports/hdk-coverage/compiled-inputs/core_common/demo/OutcomeKt.class' = (New-TestClassfileWithSource -InternalName 'demo/OutcomeKt' -SourceFileName 'Outcome.kt')
        'build/reports/hdk-coverage/compiled-inputs/core_common/demo/package-info.class' = (New-TestClassfileWithSource -InternalName 'demo/package-info' -SourceFileName 'package-info.java')
    }
    $fixtureClassIds = @($InputDocument.modules[0].class_inputs | ForEach-Object { [string]$_.class_id })
    foreach ($id in @('demo/OutcomeKt$1.class', 'demo/OutcomeKt$1$1.class')) {
        if ($id -notin $fixtureClassIds) { continue }
        $staged = "build/reports/hdk-coverage/compiled-inputs/core_common/$id"
        $internal = $id.Substring(0, $id.Length - 6)
        $defaultParent = if ($id -ceq 'demo/OutcomeKt$1.class') { 'demo/OutcomeKt' } else { 'demo/OutcomeKt$1' }
        $parent = if ($EnclosingOwnerOverrides.ContainsKey($id)) { [string]$EnclosingOwnerOverrides[$id] } else { $defaultParent }
        $contentsByPath[$staged] = New-TestClassfileWithEnclosingOwner -InternalName $internal -EnclosingInternalName $parent
    }
    if ('demo/OtherKt.class' -in $fixtureClassIds) {
        $contentsByPath['build/reports/hdk-coverage/compiled-inputs/core_common/demo/OtherKt.class'] =
            New-TestClassfileWithSource -InternalName 'demo/OtherKt' -SourceFileName 'Outcome.kt'
    }
    if ($BindFixtureBytes) {
        $allFixtureInputs = @($InputDocument.modules[0].class_inputs) + @($InputDocument.repository.class_inputs)
        foreach ($classInput in $allFixtureInputs) {
            $entryPath = ([string]$classInput.staged_path).Replace('\', '/')
            if (-not $contentsByPath.ContainsKey($entryPath)) { continue }
            $bytes = $contentsByPath[$entryPath]
            $sha = [System.Security.Cryptography.SHA256]::Create()
            try { $classInput.sha256 = ([Convert]::ToHexString($sha.ComputeHash($bytes))).ToLowerInvariant() } finally { $sha.Dispose() }
            $classInput.jacoco_class_id = Get-JaCoCoClassIdFromBytes -Bytes $bytes
        }
        foreach ($retainedClass in @($Inventory.modules[0].retained_classes)) {
            $fixtureInput = @($InputDocument.modules[0].class_inputs | Where-Object { [string]$_.class_id -ceq [string]$retainedClass.class_id })
            if ($fixtureInput.Count -eq 1) { $retainedClass.sha256 = [string]$fixtureInput[0].sha256 }
        }
    }
    $included = @($InputDocument.modules[0].class_inputs | Where-Object { $_.report_included -eq $true })[0]
    $reportText = "<?xml version=`"1.0`"?><report name=`"fixture`"><package name=`"demo`"><class name=`"demo/OutcomeKt`" id=`"$($included.jacoco_class_id)`"><counter type=`"INSTRUCTION`" missed=`"3`" covered=`"2`"/></class><counter type=`"INSTRUCTION`" missed=`"3`" covered=`"2`"/><counter type=`"BRANCH`" missed=`"1`" covered=`"1`"/></package><counter type=`"INSTRUCTION`" missed=`"3`" covered=`"2`"/><counter type=`"BRANCH`" missed=`"1`" covered=`"1`"/></report>"
    $moduleReport = Join-Path $Root 'reports/modules/core_common.xml'
    $repoReport = Join-Path $Root 'reports/repository.xml'
    New-Item -ItemType Directory -Path (Split-Path $moduleReport) -Force | Out-Null
    Set-Content -LiteralPath $moduleReport -Value $reportText -NoNewline
    Set-Content -LiteralPath $repoReport -Value $reportText -NoNewline
    $snapshotPath = Join-Path $Root 'compiled-class-inputs.zip'
    if (Test-Path -LiteralPath $snapshotPath) { Remove-Item -LiteralPath $snapshotPath -Force }
    $archive = [System.IO.Compression.ZipFile]::Open($snapshotPath, [System.IO.Compression.ZipArchiveMode]::Create)
    try {
        foreach ($entryPath in $contentsByPath.Keys) {
            $entry = $archive.CreateEntry($entryPath, [System.IO.Compression.CompressionLevel]::Optimal)
            $stream = $entry.Open()
            try { $stream.Write($contentsByPath[$entryPath], 0, $contentsByPath[$entryPath].Length) } finally { $stream.Dispose() }
        }
    } finally { $archive.Dispose() }
    $sourceSnapshotPath = Join-Path $Root 'source-inputs.zip'
    if (Test-Path -LiteralPath $sourceSnapshotPath) { Remove-Item -LiteralPath $sourceSnapshotPath -Force }
    $sourceArchive = [System.IO.Compression.ZipFile]::Open($sourceSnapshotPath, [System.IO.Compression.ZipArchiveMode]::Create)
    try {
        foreach ($entryPath in $sourceFixtureContents.Keys) {
            $entry = $sourceArchive.CreateEntry($entryPath, [System.IO.Compression.CompressionLevel]::Optimal)
            $stream = $entry.Open()
            try { $sourceBytes = $sourceFixtureContents[$entryPath]; $stream.Write($sourceBytes, 0, $sourceBytes.Length) } finally { $stream.Dispose() }
        }
    } finally { $sourceArchive.Dispose() }
    $classInputs = @($InputDocument.modules[0].class_inputs)
    $moduleDigest = Get-ReportInputClassDigest -ClassInputs $classInputs
    $InputDocument.modules[0].class_count = $classInputs.Count
    $InputDocument.modules[0].class_input_digest = $moduleDigest
    $InputDocument.modules[0].report_digest = Get-FileSha256 -Path $moduleReport
    $InputDocument.repository.class_count = @($InputDocument.repository.class_inputs).Count
    $InputDocument.repository.class_input_digest = Get-ReportInputClassDigest -ClassInputs @($InputDocument.repository.class_inputs)
    $InputDocument.repository.report_digest = Get-FileSha256 -Path $repoReport
    $inputPath = Join-Path $Root 'report-inputs.json'
    $InputDocument | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath $inputPath -Encoding utf8
    $counters = [PSCustomObject]@{
        analyzer_identity = 'jacoco-0.8.15'; report_inputs_digest = Get-FileSha256 -Path $inputPath
        modules = @([PSCustomObject]@{ module_path=':core:common'; report_digest=$InputDocument.modules[0].report_digest; class_input_digest=$InputDocument.modules[0].class_input_digest; instruction=[PSCustomObject]@{ covered=2; missed=3; total=5 } })
        repository = [PSCustomObject]@{ report_digest=$InputDocument.repository.report_digest; class_input_digest=$InputDocument.repository.class_input_digest; instruction=[PSCustomObject]@{ covered=2; missed=3; total=5 } }
    }
    $manifest = [PSCustomObject]@{ artifacts=@(
        [PSCustomObject]@{ path='report-inputs.json'; sha256=(Get-FileSha256 -Path $inputPath) },
        [PSCustomObject]@{ path='compiled-class-inputs.zip'; sha256=(Get-FileSha256 -Path $snapshotPath) },
        [PSCustomObject]@{ path='source-inputs.zip'; sha256=(Get-FileSha256 -Path $sourceSnapshotPath) },
        [PSCustomObject]@{ path='reports/modules/core_common.xml'; sha256=(Get-FileSha256 -Path $moduleReport) },
        [PSCustomObject]@{ path='reports/repository.xml'; sha256=(Get-FileSha256 -Path $repoReport) }
    ) }
    $Inventory | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath (Join-Path $Root 'inventory.json') -Encoding utf8
    return @{ Input=$InputDocument; Counters=$counters; Manifest=$manifest; Inventory=$Inventory; Root=$Root }
}

function Set-ReportInputFixtureZipEntry {
    param([Parameter(Mandatory = $true)][string]$ArchivePath, [Parameter(Mandatory = $true)][string]$EntryPath, [Parameter(Mandatory = $true)][byte[]]$Bytes)
    $archive = [System.IO.Compression.ZipFile]::Open($ArchivePath, [System.IO.Compression.ZipArchiveMode]::Update)
    try {
        $existing = $archive.GetEntry($EntryPath)
        if (-not $existing) { throw "Fixture ZIP entry does not exist: $EntryPath" }
        $existing.Delete()
        $entry = $archive.CreateEntry($EntryPath, [System.IO.Compression.CompressionLevel]::Optimal)
        $stream = $entry.Open()
        try { $stream.Write($Bytes, 0, $Bytes.Length) } finally { $stream.Dispose() }
    } finally { $archive.Dispose() }
}

$reportFixtureRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("chimali-report-input-" + [guid]::NewGuid().ToString('N'))
try {
    New-Item -ItemType Directory -Path $reportFixtureRoot -Force | Out-Null
    $fixtureClass = [PSCustomObject]@{
        class_id='demo/OutcomeKt.class'; sha256=('a' * 64); jacoco_class_id='123'
        report_included=$true
        instruction=[PSCustomObject]@{ covered=2; missed=3; total=5 }
        module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); compiler_task=':core:common:compileAndroidMain'
        source_path='core/common/src/androidMain/kotlin/demo/Outcome.kt'; source_sha256=('0' * 64); source_file_name='Outcome.kt'; source_mapping_kind='SourceFile'; source_owner_class_id=''
        source_snapshot_path='build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/kotlin/demo/Outcome.kt'
        output_directory='build/classes/kotlin/android/main'; class_file_path='build/classes/kotlin/android/main/demo/OutcomeKt.class'; staged_path='build/reports/hdk-coverage/compiled-inputs/core_common/demo/OutcomeKt.class'
    }
    $filteredFixtureClass = [PSCustomObject]@{
        class_id='demo/package-info.class'; sha256=('d' * 64); jacoco_class_id='456'; report_included=$false
        instruction=[PSCustomObject]@{ covered=0; missed=0; total=0 }
        module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); compiler_task=':core:common:compileAndroidMain'
        source_path='core/common/src/androidMain/java/demo/package-info.java'; source_sha256=('0' * 64); source_file_name='package-info.java'; source_mapping_kind='SourceFile'; source_owner_class_id=''
        source_snapshot_path='build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/java/demo/package-info.java'
        output_directory='build/classes/kotlin/android/main'; class_file_path='build/classes/kotlin/android/main/demo/package-info.class'; staged_path='build/reports/hdk-coverage/compiled-inputs/core_common/demo/package-info.class'
    }
    $fixtureSourceFiles = @(
        [PSCustomObject]@{ source_path='src/androidMain/kotlin/demo/Outcome.kt'; sha256=('0' * 64); snapshot_path=$fixtureClass.source_snapshot_path },
        [PSCustomObject]@{ source_path='src/androidMain/kotlin/other/Outcome.kt'; sha256=('0' * 64); snapshot_path='build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/kotlin/other/Outcome.kt' },
        [PSCustomObject]@{ source_path='src/commonMain/kotlin/demo/Outcome.kt'; sha256=('0' * 64); snapshot_path='build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/commonMain/kotlin/demo/Outcome.kt' },
        [PSCustomObject]@{ source_path='src/androidMain/java/demo/package-info.java'; sha256=('0' * 64); snapshot_path=$filteredFixtureClass.source_snapshot_path }
    )
    foreach ($sourceRecord in $fixtureSourceFiles) {
        $content = $sourceFixtureContents[$sourceRecord.snapshot_path]
        $sha = [System.Security.Cryptography.SHA256]::Create()
        try { $sourceRecord.sha256 = ([Convert]::ToHexString($sha.ComputeHash($content))).ToLowerInvariant() } finally { $sha.Dispose() }
    }
    $fixtureClass.source_sha256 = $fixtureSourceFiles[0].sha256
    $filteredFixtureClass.source_sha256 = $fixtureSourceFiles[3].sha256
    $fixtureModuleInput = [PSCustomObject]@{ module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); compiler_source_inputs=@([PSCustomObject]@{ task_path=':core:common:compileAndroidMain'; source_files=$fixtureSourceFiles }); compiler_output_directories=@([PSCustomObject]@{ task_path=':core:common:compileAndroidMain'; output_directories=@('build/classes/kotlin/android/main') }); report_path='reports/modules/core_common.xml'; class_count=2; class_input_digest=''; report_digest=''; class_inputs=@($fixtureClass, $filteredFixtureClass) }
    $fixtureInventoryModule = [PSCustomObject]@{ module_path=':core:common'; project_directory='core/common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); output_directories=@('build/classes/kotlin/android/main'); retained_classes=@([PSCustomObject]@{ class_id='demo/OutcomeKt.class'; sha256=('a' * 64) }, [PSCustomObject]@{ class_id='demo/package-info.class'; sha256=('d' * 64) }) }
    $fixtureInventory = [PSCustomObject]@{ modules=@($fixtureInventoryModule) }
    $fixtureRepoInputs = @($fixtureClass | Select-Object *)
    $fixtureRepoInputs += $filteredFixtureClass | Select-Object *
    $fixtureRepo = [PSCustomObject]@{ report_path='reports/repository.xml'; report_digest=''; class_input_digest=''; class_count=2; class_inputs=$fixtureRepoInputs }
    $fixtureRepo.class_inputs[0].module_path=':core:common'
    $reportInputSelfTestCount = 0
    $cases = @(
        @{ Name='unique inputs including JaCoCo filtered zero-instruction package-info'; Mutate=$null; Expected=$true },
        @{ Name='selected-variant source mapping'; Mutate={ param($f) foreach($record in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$record.source_mapping_kind='VariantSourceFile'} }; Expected=$true },
        @{ Name='variant source mapping rejects common expect source'; Mutate={ param($f) $common=$f.Input.modules[0].compiler_source_inputs[0].source_files|Where-Object source_path -eq 'src/commonMain/kotlin/demo/Outcome.kt'; foreach($record in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$record.source_path='core/common/src/commonMain/kotlin/demo/Outcome.kt';$record.source_sha256=$common.sha256;$record.source_snapshot_path=$common.snapshot_path;$record.source_mapping_kind='VariantSourceFile'} }; Expected=$false },
        @{ Name='filtered input falsely marked report-included'; Mutate={ param($f) $f.Input.repository.class_inputs[1].report_included=$true; $f.Input.modules[0].class_inputs[1].report_included=$true }; Expected=$false },
        @{ Name='filtered input with nonzero instructions'; Mutate={ param($f) $f.Input.repository.class_inputs[1].instruction.total=1; $f.Input.modules[0].class_inputs[1].instruction.total=1 }; Expected=$false },
        @{ Name='resealed metadata with wrong JaCoCo class ID'; Mutate={ param($f) $f.Input.repository.class_inputs[0].jacoco_class_id='999'; $f.Input.modules[0].class_inputs[0].jacoco_class_id='999' }; Expected=$false },
        @{ Name='resealed class hash and JaCoCo ID disagree with immutable inventory'; Mutate={ param($f) $bytes=[System.Text.Encoding]::UTF8.GetBytes('replacement compiled bytes'); $sha=[Security.Cryptography.SHA256]::Create(); try{$hash=([Convert]::ToHexString($sha.ComputeHash($bytes))).ToLowerInvariant()}finally{$sha.Dispose()}; $id=Get-JaCoCoClassIdFromBytes -Bytes $bytes; foreach($scope in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$scope.sha256=$hash;$scope.jacoco_class_id=$id} }; MutateAfterReseal={ param($f) $bytes=[System.Text.Encoding]::UTF8.GetBytes('replacement compiled bytes'); Set-ReportInputFixtureZipEntry -ArchivePath (Join-Path $f.Root 'compiled-class-inputs.zip') -EntryPath 'build/reports/hdk-coverage/compiled-inputs/core_common/demo/OutcomeKt.class' -Bytes $bytes; $artifact=@($f.Manifest.artifacts|Where-Object path -eq 'compiled-class-inputs.zip')[0];$artifact.sha256=Get-FileSha256 -Path (Join-Path $f.Root 'compiled-class-inputs.zip') }; Expected=$false },
        @{ Name='archived class bytes changed after metadata sealing'; MutateAfterReseal={ param($f) Set-ReportInputFixtureZipEntry -ArchivePath (Join-Path $f.Root 'compiled-class-inputs.zip') -EntryPath 'build/reports/hdk-coverage/compiled-inputs/core_common/demo/OutcomeKt.class' -Bytes ([System.Text.Encoding]::UTF8.GetBytes('altered class bytes')) }; Expected=$false },
        @{ Name='altered repository class bytes'; Mutate={ param($f) $f.Input.repository.class_inputs[0].sha256=('b' * 64) }; Expected=$false },
        @{ Name='duplicate repository class input'; Mutate={ param($f) $f.Input.repository.class_inputs += ($f.Input.repository.class_inputs[0] | Select-Object *) }; Expected=$false },
        @{ Name='duplicate module class input'; Mutate={ param($f) $f.Input.modules[0].class_inputs += ($f.Input.modules[0].class_inputs[0] | Select-Object *) }; Expected=$false },
        @{ Name='duplicate compiler source input'; Mutate={ param($f) $f.Input.modules[0].compiler_source_inputs[0].source_files += ($f.Input.modules[0].compiler_source_inputs[0].source_files[0] | Select-Object *) }; Expected=$false },
        @{ Name='missing compiler source mapping'; Mutate={ param($f) $f.Input.modules[0].compiler_source_inputs[0].source_files=@($f.Input.modules[0].compiler_source_inputs[0].source_files | Select-Object -Skip 1) }; Expected=$false },
        @{ Name='class source path is not a compiler input'; Mutate={ param($f) foreach($record in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$record.source_path='core/common/src/androidMain/kotlin/demo/Elsewhere.kt'} }; Expected=$false },
        @{ Name='single source candidate with same basename but wrong package'; Mutate={ param($f) $wrong=$f.Input.modules[0].compiler_source_inputs[0].source_files|Where-Object source_path -eq 'src/androidMain/kotlin/other/Outcome.kt'; foreach($record in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$record.source_path='core/common/src/androidMain/kotlin/other/Outcome.kt';$record.source_sha256=$wrong.sha256;$record.source_snapshot_path=$wrong.snapshot_path} }; Expected=$false },
        @{ Name='class source hash differs from archived compiler input'; Mutate={ param($f) foreach($record in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$record.source_sha256=('f' * 64)} }; Expected=$false },
        @{ Name='class SourceFile metadata does not match source binding'; Mutate={ param($f) foreach($record in @($f.Input.modules[0].class_inputs[0],$f.Input.repository.class_inputs[0])){$record.source_file_name='Other.kt'} }; Expected=$false },
        @{ Name='repository and module source origins disagree'; Mutate={ param($f) $f.Input.repository.class_inputs[0].source_path='core/common/src/androidMain/kotlin/demo/Other.kt' }; Expected=$false },
        @{ Name='unsafe compiler source path'; Mutate={ param($f) $f.Input.modules[0].compiler_source_inputs[0].source_files[0].source_path='../outside/Outcome.kt' }; Expected=$false },
        @{ Name='source archive bytes altered after metadata sealing'; MutateAfterReseal={ param($f) $replacement=[System.Text.Encoding]::UTF8.GetBytes('altered compiler source');$sourcePath=[string]$f.Input.modules[0].compiler_source_inputs[0].source_files[0].snapshot_path;Set-ReportInputFixtureZipEntry -ArchivePath (Join-Path $f.Root 'source-inputs.zip') -EntryPath $sourcePath -Bytes $replacement;$artifact=@($f.Manifest.artifacts|Where-Object path -eq 'source-inputs.zip')[0];$artifact.sha256=Get-FileSha256 -Path (Join-Path $f.Root 'source-inputs.zip') }; Expected=$false },
        @{ Name='resealed comment claims expected package while actual package differs'; Mutate={ param($f) $sourceFixtureContents['build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/kotlin/demo/Outcome.kt']=[Text.Encoding]::UTF8.GetBytes("/* package demo */`npackage other`nfun outcome() = Unit`n") }; Expected=$false },
        @{ Name='accidentally missing repository class'; Mutate={ param($f) $f.Input.repository.class_inputs=@() }; Expected=$false },
        @{ Name='altered per-class instruction accounting'; Mutate={ param($f) $f.Input.repository.class_inputs[0].instruction.total=6 }; Expected=$false },
        @{ Name='unmapped compiler output'; Mutate={ param($f) $f.Input.modules[0].class_inputs[0].output_directory='build/other'; $f.Input.repository.class_inputs[0].output_directory='build/other' }; Expected=$false },
        @{ Name='compiler output reassigned to undeclared task'; Mutate={ param($f) $f.Input.modules[0].compiler_output_directories[0].task_path=':core:common:other'; $f.Input.repository.class_inputs[0].compiler_task=':core:common:other' }; Expected=$false },
        @{ Name='unsafe class-file mapping'; Mutate={ param($f) $f.Input.modules[0].class_inputs[0].class_file_path='../outside/OutcomeKt.class'; $f.Input.repository.class_inputs[0].class_file_path='../outside/OutcomeKt.class' }; Expected=$false },
        @{ Name='class-file path disagrees with compiler output and identity'; Mutate={ param($f) $f.Input.modules[0].class_inputs[0].class_file_path='build/classes/kotlin/android/main/demo/Other.class'; $f.Input.repository.class_inputs[0].class_file_path='build/classes/kotlin/android/main/demo/Other.class' }; Expected=$false },
        @{ Name='resealed totals disagree with XML'; Mutate={ param($f) $f.Input.modules[0].class_inputs[0].instruction.total=6; $f.Input.repository.class_inputs[0].instruction.total=6 }; Expected=$false }
        @{ Name='different inline analysis scope'; Mutate={ param($f) $f.Input.analysis_scope='ModuleOnly' }; Expected=$false }
        @{ Name='noncanonical report path'; Mutate={ param($f) $f.Input.repository.report_path='../repository.xml' }; Expected=$false }
    )
    foreach ($case in $cases) {
        $caseRoot = Join-Path $reportFixtureRoot ([guid]::NewGuid().ToString('N'))
        $moduleCopy = $fixtureModuleInput | ConvertTo-Json -Depth 20 | ConvertFrom-Json
        $repoCopy = $fixtureRepo | ConvertTo-Json -Depth 20 | ConvertFrom-Json
        $document = [PSCustomObject]@{ schema_version='3.0'; analysis_scope='RepositoryClassesModuleLocalExecutionV1'; analyzer_identity='jacoco-0.8.15'; modules=@($moduleCopy); repository=$repoCopy }
        $fixture = Write-ReportInputFixture -Root $caseRoot -InputDocument $document -Inventory $fixtureInventory -BindFixtureBytes
        if ($case.Mutate) { & $case.Mutate $fixture; $fixture = Write-ReportInputFixture -Root $caseRoot -InputDocument $fixture.Input -Inventory $fixture.Inventory }
        if ($case.MutateAfterReseal) { & $case.MutateAfterReseal $fixture }
        $result = Test-ReportInputInventory -BundlePath $caseRoot -Manifest $fixture.Manifest -Counters $fixture.Counters -Inventory $fixture.Inventory
        if ($result.IsValid -ne $case.Expected) { throw "Report-input provenance fixture '$($case.Name)' expected $($case.Expected): $($result.Errors -join '; ')" }
        if ($case.Name -ceq 'resealed comment claims expected package while actual package differs') {
            $sourceFixtureContents['build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/src/androidMain/kotlin/demo/Outcome.kt'] = [Text.Encoding]::UTF8.GetBytes("package demo`nfun outcome() = Unit`n")
        }
        $reportInputSelfTestCount++
    }
    # Kotlin-generated nested classes can reach their source-owning class through
    # multiple EnclosingMethod links. Verify the valid chain and fail closed when a
    # different existing class happens to share the same source path and hash.
    $nestedRoot = Join-Path $reportFixtureRoot 'nested-enclosing-chain'
    $nestedModule = $fixtureModuleInput | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $nestedRepo = $fixtureRepo | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $nestedInputs = @()
    foreach ($id in @('demo/OutcomeKt$1.class', 'demo/OutcomeKt$1$1.class')) {
        $staged = "build/reports/hdk-coverage/compiled-inputs/core_common/$id"
        $nestedInputs += [PSCustomObject]@{
            class_id=$id; sha256=('0' * 64); jacoco_class_id='0'; report_included=$false
            instruction=[PSCustomObject]@{ covered=0; missed=0; total=0 }
            module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); compiler_task=':core:common:compileAndroidMain'
            source_path=$fixtureClass.source_path; source_sha256=$fixtureClass.source_sha256; source_file_name=''; source_mapping_kind='EnclosingClass'; source_owner_class_id='demo/OutcomeKt.class'
            source_snapshot_path=$fixtureClass.source_snapshot_path; output_directory='build/classes/kotlin/android/main'; class_file_path="build/classes/kotlin/android/main/$id"; staged_path=$staged
        }
    }
    $unrelatedOwner = [PSCustomObject]@{
        class_id='demo/OtherKt.class'; sha256=('0' * 64); jacoco_class_id='0'; report_included=$false
        instruction=[PSCustomObject]@{ covered=0; missed=0; total=0 }
        module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); compiler_task=':core:common:compileAndroidMain'
        source_path=$fixtureClass.source_path; source_sha256=$fixtureClass.source_sha256; source_file_name='Outcome.kt'; source_mapping_kind='SourceFile'; source_owner_class_id=''
        source_snapshot_path=$fixtureClass.source_snapshot_path; output_directory='build/classes/kotlin/android/main'; class_file_path='build/classes/kotlin/android/main/demo/OtherKt.class'; staged_path='build/reports/hdk-coverage/compiled-inputs/core_common/demo/OtherKt.class'
    }
    $nestedInputs += $unrelatedOwner
    $nestedModule.class_inputs = @($nestedModule.class_inputs) + $nestedInputs
    $nestedRepo.class_inputs = @($nestedRepo.class_inputs) + $nestedInputs
    $nestedInventory = $fixtureInventory | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    foreach ($classInput in $nestedInputs) { $nestedInventory.modules[0].retained_classes += [PSCustomObject]@{class_id=$classInput.class_id;sha256=('0' * 64)} }
    $nestedDocument = [PSCustomObject]@{ schema_version='3.0'; analysis_scope='RepositoryClassesModuleLocalExecutionV1'; analyzer_identity='jacoco-0.8.15'; modules=@($nestedModule); repository=$nestedRepo }
    $nestedBaseDocument = $nestedDocument | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $nestedBaseInventory = $nestedInventory | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $nestedFixture = Write-ReportInputFixture -Root $nestedRoot -InputDocument $nestedDocument -Inventory $nestedInventory -BindFixtureBytes
    $nestedResult = Test-ReportInputInventory -BundlePath $nestedRoot -Manifest $nestedFixture.Manifest -Counters $nestedFixture.Counters -Inventory $nestedFixture.Inventory
    if (-not $nestedResult.IsValid) { throw "Transitive enclosing-class source ownership should verify: $($nestedResult.Errors -join '; ')" }
    $reportInputSelfTestCount++
    $unrelatedInput = @($nestedFixture.Input.modules[0].class_inputs | Where-Object class_id -ceq 'demo/OtherKt.class')
    $nestedTarget = @($nestedFixture.Input.modules[0].class_inputs | Where-Object class_id -ceq 'demo/OutcomeKt$1.class')
    if ($unrelatedInput.Count -ne 1 -or $nestedTarget.Count -ne 1 -or
        [string]$unrelatedInput[0].source_path -cne [string]$nestedTarget[0].source_path -or
        [string]$unrelatedInput[0].source_sha256 -cne [string]$nestedTarget[0].source_sha256) {
        throw 'The unrelated-owner negative control must share the nested source path and hash'
    }
    foreach ($record in @($nestedFixture.Input.modules[0].class_inputs | Where-Object class_id -ceq 'demo/OutcomeKt$1.class')) { $record.source_owner_class_id='demo/OtherKt.class' }
    foreach ($record in @($nestedFixture.Input.repository.class_inputs | Where-Object class_id -ceq 'demo/OutcomeKt$1.class')) { $record.source_owner_class_id='demo/OtherKt.class' }
    $nestedFixture = Write-ReportInputFixture -Root $nestedRoot -InputDocument $nestedFixture.Input -Inventory $nestedFixture.Inventory
    $nestedInvalid = Test-ReportInputInventory -BundlePath $nestedRoot -Manifest $nestedFixture.Manifest -Counters $nestedFixture.Counters -Inventory $nestedFixture.Inventory
    if ($nestedInvalid.IsValid -or -not (($nestedInvalid.Errors -join '; ').Contains('not in the compiled class ancestry'))) {
        throw "An unrelated existing class with the same source path/hash must fail ancestry validation: $($nestedInvalid.Errors -join '; ')"
    }
    $reportInputSelfTestCount++

    $cycleRoot = Join-Path $reportFixtureRoot 'cyclic-enclosing-chain'
    $cycleDocument = $nestedBaseDocument | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $cycleInventory = $nestedBaseInventory | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $cycleFixture = Write-ReportInputFixture -Root $cycleRoot -InputDocument $cycleDocument -Inventory $cycleInventory -BindFixtureBytes -EnclosingOwnerOverrides @{
        'demo/OutcomeKt$1.class'='demo/OutcomeKt$1$1'
        'demo/OutcomeKt$1$1.class'='demo/OutcomeKt$1'
    }
    $cycleResult = Test-ReportInputInventory -BundlePath $cycleRoot -Manifest $cycleFixture.Manifest -Counters $cycleFixture.Counters -Inventory $cycleFixture.Inventory
    if ($cycleResult.IsValid -or -not (($cycleResult.Errors -join '; ').Contains('contains a cycle'))) {
        throw "A cyclic enclosing-class chain must fail closed: $($cycleResult.Errors -join '; ')"
    }
    $reportInputSelfTestCount++

    $brokenRoot = Join-Path $reportFixtureRoot 'broken-enclosing-chain'
    $brokenDocument = $nestedBaseDocument | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $brokenInventory = $nestedBaseInventory | ConvertTo-Json -Depth 20 | ConvertFrom-Json
    $brokenFixture = Write-ReportInputFixture -Root $brokenRoot -InputDocument $brokenDocument -Inventory $brokenInventory -BindFixtureBytes -EnclosingOwnerOverrides @{
        'demo/OutcomeKt$1.class'='demo/MissingKt'
    }
    $brokenResult = Test-ReportInputInventory -BundlePath $brokenRoot -Manifest $brokenFixture.Manifest -Counters $brokenFixture.Counters -Inventory $brokenFixture.Inventory
    if ($brokenResult.IsValid -or -not (($brokenResult.Errors -join '; ').Contains('not in the compiled class ancestry'))) {
        throw "A broken enclosing-class chain must fail closed: $($brokenResult.Errors -join '; ')"
    }
    $reportInputSelfTestCount++
    $missingInventoryRoot = Join-Path $reportFixtureRoot 'missing-inventory'
    $missingInventoryDoc = [PSCustomObject]@{ schema_version='3.0'; analysis_scope='RepositoryClassesModuleLocalExecutionV1'; analyzer_identity='jacoco-0.8.15'; modules=@($fixtureModuleInput); repository=$fixtureRepo }
    $missingInventoryFixture = Write-ReportInputFixture -Root $missingInventoryRoot -InputDocument $missingInventoryDoc -Inventory $fixtureInventory -BindFixtureBytes
    Remove-Item -LiteralPath (Join-Path $missingInventoryRoot 'inventory.json') -Force
    $missingInventoryResult = Test-ComparisonRepositoryEvidence -BundlePath $missingInventoryRoot -Manifest $missingInventoryFixture.Manifest -Counters $missingInventoryFixture.Counters
    if ($missingInventoryResult.IsValid -or -not (($missingInventoryResult.Errors -join '; ').Contains('Production inventory is required'))) {
        throw "A baseline without production inventory must fail closed: $($missingInventoryResult.Errors -join '; ')"
    }
    $reportInputSelfTestCount++
} finally {
    if (Test-Path -LiteralPath $reportFixtureRoot) { Remove-Item -LiteralPath $reportFixtureRoot -Recurse -Force }
}
Write-Host "Report-input provenance checks passed: $reportInputSelfTestCount; failed: 0" -ForegroundColor Green

# Removed-module proof contract: a real, fully bound removal may be accounted for;
# omissions and mutated/incomplete proofs remain fail-closed.
$removedProofFixture = [PSCustomObject]@{
    schema = 'ChimaliRemovedModuleProofV2'
    target_original_commit = 'target-original-commit'
    target_original_tree = 'target-original-tree'
    target_tested_commit = 'target-tested-commit'
    target_tested_tree = 'target-tested-tree'
    candidate_commit = 'candidate-commit'
    candidate_tree = 'candidate-tree'
    target_inventory_digest = ('a' * 64)
    target_counters_digest = ('c' * 64)
    removed_modules = @([PSCustomObject]@{
        module_path = ':core:bluetooth'
        disposition = 'RemovedFromCandidate'
        target_inventory_entry_digest = ('b' * 64)
        candidate_project_absent = $true
        candidate_source_absent = $true
        target_instruction = [PSCustomObject]@{ covered = 304; missed = 61; total = 365 }
        target_branch = [PSCustomObject]@{ covered = 12; missed = 9; total = 21 }
        target_retained_class_count = 7
    })
}
$removedProofCases = @(
    @{ Name = 'legitimate removal'; Proof = $removedProofFixture; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $true },
    @{ Name = 'accidental omission without proof'; Proof = [PSCustomObject]@{}; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered original target commit'; Proof = $removedProofFixture; OriginalCommit = 'other-original-commit'; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered candidate tree'; Proof = $removedProofFixture; TestedTree = 'target-tested-tree'; CandidateTree = 'other-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered candidate commit'; Proof = $removedProofFixture; TestedTree = 'target-tested-tree'; CandidateCommit = 'other-candidate-commit'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered original target tree'; Proof = $removedProofFixture; OriginalTree = 'other-original-tree'; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered tested target commit'; Proof = $removedProofFixture; TestedCommit = 'other-tested-commit'; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered tested target tree'; Proof = $removedProofFixture; TestedTree = 'other-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'legacy incomplete schema'; Proof = ($removedProofFixture | ConvertTo-Json -Depth 8 | ConvertFrom-Json); TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false },
    @{ Name = 'altered target inventory'; Proof = $removedProofFixture; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('c' * 64); Expected = $false }
)
$removedProofCases += @{ Name = 'altered target counters digest'; Proof = $removedProofFixture; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); CountersDigest = ('d' * 64); Expected = $false }
$removedProofCases += @{ Name = 'incomplete absence evidence'; Proof = 'incomplete'; TestedTree = 'target-tested-tree'; CandidateTree = 'candidate-tree'; InventoryDigest = ('a' * 64); Expected = $false }
foreach ($removedProofCase in $removedProofCases) {
    $caseProof = if ($removedProofCase.Proof -eq 'incomplete') {
        $copy = $removedProofFixture | ConvertTo-Json -Depth 8 | ConvertFrom-Json
        $copy.removed_modules[0].candidate_source_absent = $false
        $copy
    } else { $removedProofCase.Proof }
    if ($removedProofCase.Name -eq 'legacy incomplete schema') { $caseProof.schema = 'ChimaliRemovedModuleProofV1' }
    $removedProofResult = Test-RemovedModuleProof -Proof $caseProof `
        -ExpectedOriginalTargetCommit $(if ($removedProofCase.OriginalCommit) { $removedProofCase.OriginalCommit } else { 'target-original-commit' }) -ExpectedOriginalTargetTree $(if ($removedProofCase.OriginalTree) { $removedProofCase.OriginalTree } else { 'target-original-tree' }) `
        -ExpectedTestedTargetCommit $(if ($removedProofCase.TestedCommit) { $removedProofCase.TestedCommit } else { 'target-tested-commit' }) -ExpectedTestedTargetTree $removedProofCase.TestedTree `
        -ExpectedCandidateCommit $(if ($removedProofCase.CandidateCommit) { $removedProofCase.CandidateCommit } else { 'candidate-commit' }) -ExpectedCandidateTree $removedProofCase.CandidateTree `
        -ExpectedTargetInventoryDigest $removedProofCase.InventoryDigest -ExpectedTargetCountersDigest $(if ($removedProofCase.CountersDigest) { $removedProofCase.CountersDigest } else { 'c' * 64 }) `
        -AllowedRemovedModules @(':core:bluetooth') -Label $removedProofCase.Name
    if ($removedProofResult.IsValid -ne $removedProofCase.Expected) {
        throw "Removed-module proof contract failed: $($removedProofCase.Name): $($removedProofResult.Errors -join '; ')"
    }
}

$proofTargetCounters = [PSCustomObject]@{ modules = @([PSCustomObject]@{
    module_path = ':core:bluetooth'; instruction = [PSCustomObject]@{ covered = 304; missed = 61; total = 365 };
    branch = [PSCustomObject]@{ covered = 12; missed = 9; total = 21 };
    execution_compatibility = [PSCustomObject]@{ retained_class_count = 7 }
}) }
$proofCountsGood = Test-RemovedModuleProof -Proof $removedProofFixture -ExpectedOriginalTargetCommit 'target-original-commit' -ExpectedOriginalTargetTree 'target-original-tree' `
    -ExpectedTestedTargetCommit 'target-tested-commit' -ExpectedTestedTargetTree 'target-tested-tree' `
    -ExpectedCandidateCommit 'candidate-commit' -ExpectedCandidateTree 'candidate-tree' -ExpectedTargetInventoryDigest ('a' * 64) `
    -ExpectedTargetCountersDigest ('c' * 64) -AllowedRemovedModules @(':core:bluetooth') -TargetCounters $proofTargetCounters -Label 'target counts preserved'
$proofCountsTampered = $removedProofFixture | ConvertTo-Json -Depth 8 | ConvertFrom-Json
$proofCountsTampered.removed_modules[0].target_instruction.covered = 303
$proofCountsBad = Test-RemovedModuleProof -Proof $proofCountsTampered -ExpectedOriginalTargetCommit 'target-original-commit' -ExpectedOriginalTargetTree 'target-original-tree' `
    -ExpectedTestedTargetCommit 'target-tested-commit' -ExpectedTestedTargetTree 'target-tested-tree' `
    -ExpectedCandidateCommit 'candidate-commit' -ExpectedCandidateTree 'candidate-tree' -ExpectedTargetInventoryDigest ('a' * 64) `
    -ExpectedTargetCountersDigest ('c' * 64) -AllowedRemovedModules @(':core:bluetooth') -TargetCounters $proofTargetCounters -Label 'tampered target counts'
if (-not $proofCountsGood.IsValid -or $proofCountsBad.IsValid) { throw 'Removed-module proof did not preserve exact published target module counters' }


# Removed-module accounting preserves the target's measured module counters,
# while candidate repository totals are formed only from modules still present.
$targetAccountingModules = @(
    [PSCustomObject]@{ module_path = ':core:bluetooth'; instruction = [PSCustomObject]@{ covered = 304; missed = 61 }; branch = [PSCustomObject]@{ covered = 12; missed = 9 } },
    [PSCustomObject]@{ module_path = ':core:security'; instruction = [PSCustomObject]@{ covered = 810; missed = 190 }; branch = [PSCustomObject]@{ covered = 80; missed = 20 } }
)
$candidateAccountingModules = @(
    [PSCustomObject]@{ module_path = ':core:security'; instruction = [PSCustomObject]@{ covered = 700; missed = 300 }; branch = [PSCustomObject]@{ covered = 70; missed = 30 } }
)
$removedAccountingTargetModule = $targetAccountingModules | Where-Object module_path -eq ':core:bluetooth'
$candidateRepoCovered = [System.Numerics.BigInteger]::Zero
$candidateRepoMissed = [System.Numerics.BigInteger]::Zero
foreach ($module in $candidateAccountingModules) {
    $candidateRepoCovered += [System.Numerics.BigInteger]$module.instruction.covered
    $candidateRepoMissed += [System.Numerics.BigInteger]$module.instruction.missed
}
if (-not $removedAccountingTargetModule -or $removedAccountingTargetModule.instruction.covered -ne 304 -or
    $candidateRepoCovered -ne 700 -or $candidateRepoMissed -ne 300) {
    throw 'Removed-module accounting changed target counters or included removed code in the candidate repository aggregate'
}
$removedFloor = Test-ExactFloorRatio -Covered 304 -Missed 61 -MinimumPercent 20
$remainingFloor = Test-ExactFloorRatio -Covered 700 -Missed 300 -MinimumPercent 60
$remainingRegression = Test-ExactRegressionRatio -CandidateCovered 700 -CandidateMissed 300 -BaselineCovered 810 -BaselineMissed 190
if (-not $removedFloor.Passed -or -not $remainingFloor.Passed -or -not $remainingRegression.Applicable -or $remainingRegression.Passed) {
    throw 'Removed-module Tier 2 floor or remaining-module regression treatment is incorrect'
}

function New-FixtureRuntimeIdentity {
    param([Parameter(Mandatory = $true)]$Policy)
    $javaCompilers = @()
    $kotlinCompilers = @()
    $hostTests = @()
    foreach ($moduleProperty in $Policy.production_scope.variants.PSObject.Properties) {
        $modulePath = [string]$moduleProperty.Name
        $compilation = $Policy.production_scope.compilations.($moduleProperty.Value)
        foreach ($task in @($compilation.compiler_tasks)) {
            $record = [PSCustomObject]@{
                task_path = "$modulePath`:$task"; java_version = '21'; java_runtime_version = '21.0.1+12-LTS'; java_vendor = 'JetBrains s.r.o.'
            }
            if ([string]$task -match 'JavaWithJavac$') { $javaCompilers += $record }
            else { $record | Add-Member -NotePropertyName execution_strategy -NotePropertyValue 'in-process'; $record | Add-Member -NotePropertyName jvm_target -NotePropertyValue '21'; $kotlinCompilers += $record }
        }
        foreach ($task in @($compilation.test_tasks)) {
            $hostTests += [PSCustomObject]@{
                task_path = "$modulePath`:$task"; java_version = '21'; java_runtime_version = '21.0.1+12-LTS';
                java_vendor = 'JetBrains s.r.o.'; identity_source = 'GradleDaemon'
            }
        }
    }
    return [PSCustomObject]@{
        schema_version = '1'
        gradle_daemon = [PSCustomObject]@{
            java_version = '21'; java_runtime_version = '21.0.1+12-LTS'; java_vendor = 'JetBrains s.r.o.';
            vm_name = 'OpenJDK 64-Bit Server VM'; architecture = 'amd64'
        }
        kotlin_execution_strategy = 'in-process'
        java_compilers = $javaCompilers
        kotlin_compilers = $kotlinCompilers
        host_test_jvms = $hostTests
        jacoco_analyzer = [PSCustomObject]@{
            engine = 'jacoco-0.8.15'; java_version = '21'; java_runtime_version = '21.0.1+12-LTS'; java_vendor = 'JetBrains s.r.o.'
        }
    }
}

$fixturePolicyForRemovalRuntime = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
$fixtureRuntimeForRemoval = New-FixtureRuntimeIdentity -Policy $fixturePolicyForRemovalRuntime
$fixtureRuntimeForRemoval.java_compilers = @($fixtureRuntimeForRemoval.java_compilers | Where-Object { $_.task_path -notlike ':core:bluetooth:*' })
$fixtureRuntimeForRemoval.kotlin_compilers = @($fixtureRuntimeForRemoval.kotlin_compilers | Where-Object { $_.task_path -notlike ':core:bluetooth:*' })
$fixtureRuntimeForRemoval.host_test_jvms = @($fixtureRuntimeForRemoval.host_test_jvms | Where-Object { $_.task_path -notlike ':core:bluetooth:*' })
$runtimeRemovalAccepted = Test-MeasurementRuntime -Runtime $fixtureRuntimeForRemoval -Policy $fixturePolicyForRemovalRuntime -ExcludedModulePaths @(':core:bluetooth')
$runtimeRemovalRejected = Test-MeasurementRuntime -Runtime $fixtureRuntimeForRemoval -Policy $fixturePolicyForRemovalRuntime
if (-not $runtimeRemovalAccepted.IsValid -or $runtimeRemovalRejected.IsValid) { throw 'Runtime accounting did not require a proof-derived removed-module exclusion' }

$optionalDeviceWorkload = [PSCustomObject]@{ optional_device_tasks = @([PSCustomObject]@{ junit_xml_directory = 'app/build/outputs/androidTest-results/connected/shrunkDebug' }) }
if (-not (Test-OptionalDeviceJUnitReport -ReportPath 'app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-app.xml' -Workload $optionalDeviceWorkload) -or
    (Test-OptionalDeviceJUnitReport -ReportPath 'app/build/test-results/testShrunkDebugUnitTest/TEST-host.xml' -Workload $optionalDeviceWorkload)) {
    throw 'Optional suite disposition did not follow the policy-owned device-test output root'
}

$FixturesDir = if ([string]::IsNullOrWhiteSpace($FixtureRoot)) { Join-Path $ScriptDir "fixtures" } else { [System.IO.Path]::GetFullPath($FixtureRoot) }
if (-not (Test-Path -LiteralPath $FixturesDir -PathType Container)) {
    Write-Error "FixtureRoot must be an existing directory: $FixturesDir"
    exit 2
}
$fixtureFiles = Get-ChildItem -LiteralPath $FixturesDir -Filter $FixturePattern -File | Where-Object {
    $_.Name -ne "package.json" -and $_.Name -ne "schema-fixture.json" -and
    ($IncludeRuntimeFixtures -or $_.Name -notin @('probe-compatibility.json', 'unmapped-production-module.json')) -and
    ($_.Name -ne 'production-verifier-entry.json' -or -not [string]::IsNullOrWhiteSpace($CurrentSchemaBundle))
}

if ($fixtureFiles.Count -eq 0) {
    Write-Error "No fixture files found matching '$FixturePattern' in $FixturesDir"
    exit 1
}

$totalPassed = 0
$totalFailed = 0
$results = @()

function New-FixtureMeasurementRuntime {
    param([Parameter(Mandatory = $true)]$Policy)
    $daemon = [PSCustomObject]@{
        java_version = '21'; java_runtime_version = '21.0.7+9'; java_vendor = 'JetBrains s.r.o.'
        vm_name = 'OpenJDK 64-Bit Server VM'; architecture = 'amd64'
    }
    $javaCompilers = @()
    $kotlinCompilers = @()
    $hostTests = @()
    foreach ($moduleProperty in $Policy.production_scope.variants.PSObject.Properties) {
        $modulePath = [string]$moduleProperty.Name
        $compilation = $Policy.production_scope.compilations.([string]$moduleProperty.Value)
        foreach ($taskName in @($compilation.compiler_tasks)) {
            $record = [PSCustomObject]@{
                task_path = "${modulePath}:$taskName"; java_version = '21'; java_runtime_version = '21.0.7+9'
                java_vendor = 'JetBrains s.r.o.'; source_compatibility = '21'; target_compatibility = '21'
                execution_strategy = 'in-process'; jvm_target = '21'
            }
            if ([string]$taskName -match 'JavaWithJavac$') { $javaCompilers += $record } else { $kotlinCompilers += $record }
        }
        foreach ($taskName in @($compilation.test_tasks)) {
            $hostTests += [PSCustomObject]@{
                task_path = "${modulePath}:$taskName"; identity_source = 'GradleDaemon'; java_version = '21'
                java_runtime_version = '21.0.7+9'; java_vendor = 'JetBrains s.r.o.'
            }
        }
    }
    return [PSCustomObject]@{
        schema_version = '1'; gradle_daemon = $daemon; kotlin_execution_strategy = 'in-process'
        java_compilers = @($javaCompilers); kotlin_compilers = @($kotlinCompilers); host_test_jvms = @($hostTests)
        jacoco_analyzer = [PSCustomObject]@{ engine = 'jacoco-0.8.15'; java_version = '21'; java_runtime_version = '21.0.7+9'; java_vendor = 'JetBrains s.r.o.' }
    }
}

foreach ($file in $fixtureFiles) {
    Write-Host "Running fixtures in $($file.Name)..." -ForegroundColor Cyan
    $content = Get-Content $file.FullName -Raw | ConvertFrom-Json

    if (-not $content.cases) {
        Write-Host "  No cases defined in $($file.Name)" -ForegroundColor Yellow
        continue
    }

    foreach ($case in $content.cases) {
        if ($SpecificCase -and $case.id -ne $SpecificCase) {
            continue
        }

        $casePassed = $false
        $errorMsg = $null

        try {
            switch -Wildcard ($file.Name) {
                "harness-byte-policy.json" {
                    $repositoryRoot = [System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $requiredFiles = @($coveragePolicy.harness_requirements.required_files)
                    $gitArguments = @('-C', $repositoryRoot, 'check-attr', 'eol', '--') + $requiredFiles
                    $attributeLines = @(& git @gitArguments 2>&1)
                    if ($LASTEXITCODE -ne 0) { throw "git check-attr failed: $($attributeLines -join '; ')" }

                    $eolByPath = @{}
                    foreach ($line in $attributeLines) {
                        if ([string]$line -notmatch '^(?<path>.+): eol: (?<value>.+)$') {
                            throw "Unexpected git check-attr output: $line"
                        }
                        $eolByPath[$Matches.path] = $Matches.value
                    }

                    foreach ($relativePath in $requiredFiles) {
                        if ($eolByPath[[string]$relativePath] -ne 'lf') {
                            throw "Required harness file does not declare eol=lf: $relativePath"
                        }
                        $absolutePath = Join-Path $repositoryRoot ([string]$relativePath).Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                        if (-not (Test-Path -LiteralPath $absolutePath -PathType Leaf)) {
                            throw "Required harness file is missing: $relativePath"
                        }
                        $fileBytes = [System.IO.File]::ReadAllBytes($absolutePath)
                        if ($fileBytes -contains [byte]13) {
                            throw "Required harness file contains a carriage-return byte: $relativePath"
                        }
                    }

                    $fixtureId = [Guid]::NewGuid().ToString('N')
                    $fixtureRoot = Join-Path ([System.IO.Path]::GetTempPath()) "hdk-harness-byte-policy-$fixtureId"
                    $sourceRoot = Join-Path $fixtureRoot 'source'
                    $cloneRoot = Join-Path $fixtureRoot 'clone'
                    try {
                        New-Item -ItemType Directory -Path $sourceRoot -Force | Out-Null
                        Copy-Item -LiteralPath (Join-Path $repositoryRoot '.gitattributes') -Destination $sourceRoot
                        foreach ($relativePath in $requiredFiles) {
                            $sourcePath = Join-Path $repositoryRoot ([string]$relativePath).Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                            $destinationPath = Join-Path $sourceRoot ([string]$relativePath).Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                            $destinationDirectory = Split-Path -Parent $destinationPath
                            New-Item -ItemType Directory -Path $destinationDirectory -Force | Out-Null
                            Copy-Item -LiteralPath $sourcePath -Destination $destinationPath
                        }

                        $gitOutput = @(& git -C $sourceRoot init --quiet 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture git init failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -C $sourceRoot config user.name 'Coverage Fixture' 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture git identity setup failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -C $sourceRoot config user.email 'coverage-fixture@example.invalid' 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture git identity setup failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -C $sourceRoot config core.autocrlf false 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture Git configuration failed: $($gitOutput -join '; ')" }
                        $gitAddPaths = @('.gitattributes') + $requiredFiles
                        $gitOutput = @(& git -C $sourceRoot add -- @gitAddPaths 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture git add failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -C $sourceRoot commit --quiet -m 'fixture: retain LF harness bytes' 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture git commit failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -c core.autocrlf=true clone --quiet --no-checkout $sourceRoot $cloneRoot 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture clone failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -C $cloneRoot config core.autocrlf true 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture clone configuration failed: $($gitOutput -join '; ')" }
                        $gitOutput = @(& git -C $cloneRoot checkout --quiet HEAD 2>&1)
                        if ($LASTEXITCODE -ne 0) { throw "Fixture checkout failed: $($gitOutput -join '; ')" }

                        foreach ($relativePath in $requiredFiles) {
                            $sourcePath = Join-Path $sourceRoot ([string]$relativePath).Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                            $clonePath = Join-Path $cloneRoot ([string]$relativePath).Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                            $sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash
                            $cloneHash = (Get-FileHash -LiteralPath $clonePath -Algorithm SHA256).Hash
                            if ($sourceHash -ne $cloneHash) { throw "Harness byte hash changed after a core.autocrlf=true clone: $relativePath" }
                            if ([System.IO.File]::ReadAllBytes($clonePath) -contains [byte]13) {
                                throw "Fresh core.autocrlf=true clone contains a carriage-return byte: $relativePath"
                            }
                        }
                    } finally {
                        if (Test-Path -LiteralPath $fixtureRoot -PathType Container) {
                            $resolvedFixtureRoot = [System.IO.Path]::GetFullPath($fixtureRoot)
                            $resolvedTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd([System.IO.Path]::DirectorySeparatorChar, [System.IO.Path]::AltDirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
                            if (-not $resolvedFixtureRoot.StartsWith($resolvedTempRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
                                throw "Refusing to remove fixture directory outside the system temp root: $resolvedFixtureRoot"
                            }
                            Remove-Item -LiteralPath $resolvedFixtureRoot -Recurse -Force
                        }
                    }

                    if ($case.expected_valid) { $casePassed = $true }
                }
                "inventory-provenance.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $fixturePolicy = $coveragePolicy | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                    if ($case.mutation -eq 'valid-custom-scope') {
                        $customCompilation = [PSCustomObject]@{ compiler_tasks = @('compileFixtureProductionKotlin'); test_tasks = @('testFixtureUnitTest') }
                        $fixturePolicy.production_scope.compilations | Add-Member -Force -NotePropertyName fixtureProduction -NotePropertyValue $customCompilation
                        $fixturePolicy.production_scope.variants | Add-Member -Force -NotePropertyName ':feature:fixture' -NotePropertyValue 'fixtureProduction'
                    }
                    $inventoryModules = @()
                    foreach ($modulePath in @($fixturePolicy.production_scope.variants.PSObject.Properties.Name)) {
                        $variant = [string]$fixturePolicy.production_scope.variants.$modulePath
                        $compilation = $fixturePolicy.production_scope.compilations.$variant
                        $module = [PSCustomObject]@{
                            module_path = [string]$modulePath
                            tier = if ($modulePath -in $fixturePolicy.tier1_modules) { 1 } else { 2 }
                            project_directory = $modulePath.TrimStart(':').Replace(':', '/')
                            selected_variant = $variant
                            compiler_tasks = @($compilation.compiler_tasks | ForEach-Object { "${modulePath}:$_" } | Sort-Object -CaseSensitive)
                            source_roots = @('src/main/kotlin')
                            output_directories = @('build/classes/fixture')
                            excluded_class_patterns = @()
                            excluded_class_sources = @()
                        }
                        $inventoryModules += $module
                    }
                    switch ([string]$case.mutation) {
                        'unapproved-variant' {
                            $module = @($inventoryModules | Where-Object { $_.module_path -eq ':app' })[0]
                            $module.selected_variant = 'release'
                            $module.compiler_tasks = @(':app:compileReleaseKotlin')
                        }
                        'omit-owner' { $inventoryModules = @($inventoryModules | Where-Object { $_.module_path -ne ':core:data' }) }
                        'compiler-boundary' { $inventoryModules[0].compiler_tasks = @(':app:compileDebugKotlin') }
                        'output-boundary' { $inventoryModules[0].output_directories = @('../outside/classes') }
                        'unproven-exclusion' { $inventoryModules[0].excluded_class_patterns = @('com/chimali/HandWritten.class') }
                    }
                    $binding = Test-ComparisonInventoryStructure -InventoryModules $inventoryModules -Policy $fixturePolicy -Label 'Candidate'
                    if ($case.expected_valid -and $binding.IsValid) { $casePassed = $true }
                    elseif (-not $case.expected_valid -and -not $binding.IsValid -and ($binding.Errors | Where-Object { $_ -like "*$($case.expected_error)*" })) { $casePassed = $true }
                    else { $errorMsg = "Inventory provenance unexpected result; valid=$($binding.IsValid) errors=$($binding.Errors -join '; ')" }
                }
                "workload-inventory.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $hostTasks = @()
                    foreach ($modulePath in @($coveragePolicy.production_scope.variants.PSObject.Properties.Name)) {
                        $variant = [string]$coveragePolicy.production_scope.variants.$modulePath
                        foreach ($taskName in @($coveragePolicy.production_scope.compilations.$variant.test_tasks)) {
                            $hostTasks += [PSCustomObject]@{
                                task_path = "${modulePath}:$taskName"
                                disposition = 'Applicable'
                                junit_xml_directory = "$($modulePath.TrimStart(':').Replace(':', '/'))/build/test-results/$taskName"
                            }
                        }
                    }
                    $workload = [PSCustomObject]@{
                        host_test_tasks = $hostTasks
                        required_device_tasks = @($coveragePolicy.required_workload.required_device_test_modules | ForEach-Object {
                            $excludedClasses = if ([string]$_ -eq ':feature:fido2') { @(@($coveragePolicy.required_workload.routine_device_test_exclusions.':feature:fido2' | ForEach-Object { [string]$_.class_name }) + @($coveragePolicy.required_workload.routine_device_test_class_exclusions.':feature:fido2' | ForEach-Object { [string]$_.class_name })) } else { @() }
                            [PSCustomObject]@{ module_path = [string]$_; task_path = "${_}:$($coveragePolicy.required_workload.device_test_tasks.$_)"; excluded_test_classes = $excludedClasses; junit_xml_directory = "$($_.ToString().TrimStart(':').Replace(':', '/'))/build/outputs/androidTest-results/connected/androidMain" }
                        })
                        optional_device_tasks = @($coveragePolicy.required_workload.optional_device_test_modules | ForEach-Object {
                            [PSCustomObject]@{ module_path = [string]$_; task_path = "${_}:$($coveragePolicy.required_workload.device_test_tasks.$_)"; excluded_test_classes = @(); junit_xml_directory = "$($_.ToString().TrimStart(':').Replace(':', '/'))/build/outputs/androidTest-results/connected/shrunkDebug" }
                        })
                    }
                    switch ([string]$case.mutation) {
                        'omit-host' { $workload.host_test_tasks = @($workload.host_test_tasks | Select-Object -Skip 1) }
                        'duplicate-host' { $workload.host_test_tasks += $workload.host_test_tasks[0] }
                        'reassign-host' { $workload.host_test_tasks[0].task_path = ':feature:settings:testShrunkDebugUnitTest' }
                        'omit-device' { $workload.required_device_tasks = @($workload.required_device_tasks | Select-Object -Skip 1) }
                        'broad-device' { $workload.required_device_tasks[0].task_path = ':feature:connectedAndroidTest' }
                        'omit-routine-exclusion-evidence' { $workload.required_device_tasks[0].PSObject.Properties.Remove('excluded_test_classes') }
                        'reorder-exclusion-evidence' {
                            $fidoTask = @($workload.required_device_tasks | Where-Object { $_.module_path -eq ':feature:fido2' })[0]
                            $fidoTask.excluded_test_classes = @($fidoTask.excluded_test_classes[($fidoTask.excluded_test_classes.Count - 1)..0])
                        }
                        'historical-routine-exclusions-absent' {
                            $fidoTask = @($workload.required_device_tasks | Where-Object { $_.module_path -eq ':feature:fido2' })[0]
                            $fidoTask.excluded_test_classes = @()
                        }
                        'omit-source-optional-exclusion' {
                            $fidoTask = @($workload.required_device_tasks | Where-Object { $_.module_path -eq ':feature:fido2' })[0]
                            $optionalClass = [string]$coveragePolicy.required_workload.routine_device_test_class_exclusions.':feature:fido2'[0].class_name
                            $fidoTask.excluded_test_classes = @($fidoTask.excluded_test_classes | Where-Object { [string]$_ -cne $optionalClass })
                        }
                        'include-source-optional-excluded-suite' {
                            $fidoTask = @($workload.required_device_tasks | Where-Object { $_.module_path -eq ':feature:fido2' })[0]
                            $optionalClass = [string]$coveragePolicy.required_workload.routine_device_test_class_exclusions.':feature:fido2'[0].class_name
                            $fidoTask.excluded_test_classes = @($fidoTask.excluded_test_classes | Where-Object { [string]$_ -cne $optionalClass })
                        }
                        'broad-root' { $workload.host_test_tasks[0].junit_xml_directory = 'core/build/test-results' }
                    }
                    $inventory = Test-WorkloadTaskInventory -Workload $workload -Policy $coveragePolicy
                    $suiteRecords = @($workload.host_test_tasks | Where-Object { $_.disposition -eq 'Applicable' }) + @($workload.required_device_tasks) + @($workload.optional_device_tasks)
                    $suites = @()
                    foreach ($suiteRecord in $suiteRecords) {
                        $suiteRoot = ([string]$suiteRecord.junit_xml_directory).Replace('\', '/').TrimEnd('/')
                        $suites += [PSCustomObject]@{ suite_identity = "$suiteRoot/TEST-inventory.xml|0|fixture"; tests = 1 }
                    }
                    if ($case.mutation -eq 'zero-required-device-suite') {
                        $requiredRoot = ([string]$workload.required_device_tasks[0].junit_xml_directory).Replace('\', '/').TrimEnd('/')
                        ($suites | Where-Object { $_.suite_identity.StartsWith("$requiredRoot/", [System.StringComparison]::OrdinalIgnoreCase) })[0].tests = 0
                    }
                    if ($case.mutation -eq 'zero-optional-device-suite') {
                        $optionalRoot = ([string]$workload.optional_device_tasks[0].junit_xml_directory).Replace('\', '/').TrimEnd('/')
                        ($suites | Where-Object { $_.suite_identity.StartsWith("$optionalRoot/", [System.StringComparison]::OrdinalIgnoreCase) })[0].tests = 0
                    }
                    if ($case.mutation -eq 'include-routine-excluded-suite') {
                        $fidoTask = @($workload.required_device_tasks | Where-Object { $_.module_path -eq ':feature:fido2' })[0]
                        $excludedClass = [string]$fidoTask.excluded_test_classes[0]
                        $fidoRoot = ([string]$fidoTask.junit_xml_directory).Replace('\', '/').TrimEnd('/')
                        $suites += [PSCustomObject]@{ suite_identity = "$fidoRoot/TEST-device.xml|1|$excludedClass"; suite_name = $excludedClass; tests = 1 }
                    }
                    if ($case.mutation -eq 'include-source-optional-excluded-suite') {
                        $fidoTask = @($workload.required_device_tasks | Where-Object { $_.module_path -eq ':feature:fido2' })[0]
                        $optionalClass = [string]$coveragePolicy.required_workload.routine_device_test_class_exclusions.':feature:fido2'[0].class_name
                        $fidoRoot = ([string]$fidoTask.junit_xml_directory).Replace('\', '/').TrimEnd('/')
                        $suites += [PSCustomObject]@{ suite_identity = "$fidoRoot/TEST-optional-device.xml|1|$optionalClass"; suite_name = $optionalClass; tests = 1 }
                    }
                    $execution = Test-WorkloadSuiteExecutionCounts -Workload $workload -Suites $suites -Policy $coveragePolicy
                    $combinedErrors = @($inventory.Errors) + @($execution.Errors)
                    if ($case.expected_valid -and $combinedErrors.Count -eq 0) { $casePassed = $true }
                    elseif (-not $case.expected_valid -and ($combinedErrors | Where-Object { $_ -like "*$($case.expected_error)*" })) { $casePassed = $true }
                    else { $errorMsg = "Workload inventory unexpected result; errors=$($combinedErrors -join '; ')" }
                }
                "junit-workload.json" {
                    $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-junit-workload-' + [guid]::NewGuid().ToString('N'))
                    try {
                        $hostDir = Join-Path $tempRoot 'core/domain/build/test-results/testDebugUnitTest'
                        $deviceDir = Join-Path $tempRoot 'core/common/build/outputs/androidTest-results/connected/androidMain'
                        $staleDir = Join-Path $tempRoot 'feature/removed/build/test-results/testDebugUnitTest'
                        New-Item -ItemType Directory -Path $hostDir,$deviceDir,$staleDir -Force | Out-Null
                        Set-Content -LiteralPath (Join-Path $hostDir 'TEST-host.xml') -Value '<testsuite name="host" tests="1"><testcase name="host-case" /></testsuite>'
                        Set-Content -LiteralPath (Join-Path $deviceDir 'TEST-device.xml') -Value '<testsuite name="device" tests="1"><testcase name="device-case" /></testsuite>'
                        Set-Content -LiteralPath (Join-Path $staleDir 'TEST-stale.xml') -Value '<testsuite name="stale" tests="99" />'
                        $workload = [PSCustomObject]@{
                            host_test_tasks = @([PSCustomObject]@{ task_path = ':core:domain:testDebugUnitTest'; disposition = 'Applicable'; executed = $true; junit_xml_directory = 'core/domain/build/test-results/testDebugUnitTest' })
                            required_device_tasks = @([PSCustomObject]@{ task_path = ':core:common:connectedAndroidDeviceTest'; executed = $true; excluded_test_classes = @(); junit_xml_directory = 'core/common/build/outputs/androidTest-results/connected/androidMain' })
                            optional_device_tasks = @()
                        }
                        if ($case.mode -eq 'missing-file') { Remove-Item -LiteralPath (Join-Path $deviceDir 'TEST-device.xml') }
                        if ($case.mode -eq 'missing-directory') { Remove-Item -LiteralPath $deviceDir -Recurse -Force }
                        if ($case.mode -eq 'traversal') { $workload.required_device_tasks[0].junit_xml_directory = '../outside/test-results' }
                        if ($case.mode -eq 'zero-required-device') { Set-Content -LiteralPath (Join-Path $deviceDir 'TEST-device.xml') -Value '<testsuite name="device" tests="0" failures="0" errors="0" skipped="0" />' }
                        if ($case.mode -eq 'optional-empty') {
                            $workload.optional_device_tasks = @($workload.required_device_tasks)
                            $workload.required_device_tasks = @()
                            Set-Content -LiteralPath (Join-Path $deviceDir 'TEST-device.xml') -Value '<testsuite name="device" tests="0" failures="0" errors="0" skipped="0" />'
                        }
                        $result = Get-TaskOwnedJUnitReports -RepositoryRoot $tempRoot -Workload $workload
                        if ($case.binding_mode) {
                            $artifactPaths = @(
                                'reports/tests/core/domain/build/test-results/testDebugUnitTest/TEST-host.xml',
                                'reports/tests/core/common/build/outputs/androidTest-results/connected/androidMain/TEST-device.xml'
                            )
                            if ($case.binding_mode -eq 'unowned') { $artifactPaths += 'reports/tests/feature/removed/build/test-results/testDebugUnitTest/TEST-stale.xml' }
                            if ($case.binding_mode -eq 'missing-device') { $artifactPaths = @($artifactPaths | Where-Object { $_ -notlike '*core/common/*' }) }
                            $binding = Test-WorkloadJUnitArtifactBinding -Workload $workload -ArtifactPaths $artifactPaths
                            if ($case.expected_valid -and $binding.IsValid) { $casePassed = $true }
                            elseif (-not $case.expected_valid -and -not $binding.IsValid -and ($binding.Errors | Where-Object { $_ -like "*$($case.expected_error)*" })) { $casePassed = $true }
                            else { $errorMsg = "JUnit artifact binding unexpected result; valid=$($binding.IsValid) errors=$($binding.Errors -join '; ')" }
                        } elseif ($case.mode -eq 'success') {
                            $names = @($result.Files | ForEach-Object { $_.Name } | Sort-Object)
                            if ($result.Errors.Count -eq 0 -and $names.Count -eq 2 -and 'TEST-stale.xml' -notin $names) { $casePassed = $true }
                            else { $errorMsg = "Expected only the two workload-owned reports; got files=$($names -join ',') errors=$($result.Errors -join '; ')" }
                        } elseif ($case.mode -eq 'optional-empty') {
                            if ($result.Errors.Count -eq 0 -and $result.Files.Count -eq 2) { $casePassed = $true }
                            else { $errorMsg = "Expected explicitly optional zero-test report to remain valid; errors=$($result.Errors -join '; ')" }
                        } elseif ($result.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }) { $casePassed = $true }
                        else { $errorMsg = "Expected an error matching '$($case.expected_error)', got: $($result.Errors -join '; ')" }
                    } finally {
                        if (Test-Path -LiteralPath $tempRoot) { Remove-Item -LiteralPath $tempRoot -Recurse -Force }
                    }
                }
                "artifact-download-binding.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-artifact-download-binding-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production artifact binding case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "unmapped-production-module.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-unmapped-production-module-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Runtime production inventory ownership case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "trusted-reporter-binding.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-trusted-reporter-binding-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production reporter-binding case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "report-final-binding.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-report-final-binding-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production final reporter-binding case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "report-live-conclusion.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-report-live-conclusion-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production live-conclusion case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "live-candidate-binding.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-live-candidate-binding-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production live-binding case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "candidate-tree.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-candidate-tree-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript `
                        -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline product-tree identity case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "integration-event-validation.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-integration-event-validation-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production integration-event case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "workflow-run-binding.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-workflow-run-binding-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production workflow identity case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "live-pr-target.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-live-pr-target-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline production live PR freshness case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "production-verifier-entry.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-verifier-counter-fixture.ps1'
                    $repositoryRoot = [System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))
                    $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript `
                        -RepositoryRoot $repositoryRoot -SourceBundle $CurrentSchemaBundle -Case ([string]$case.id) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Current-schema production verifier case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "test-policy-dispatcher.json" {
                    if ($case.id -eq 'DISPATCH_001_UNKNOWN_SUITE_FAILS') {
                        $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-unknown-suite-' + [guid]::NewGuid().ToString('N'))
                        New-Item -ItemType Directory -Path $tempRoot -Force | Out-Null
                        try {
                            $unknownFixturePath = Join-Path $tempRoot 'unknown-suite.json'
                            @{ cases = @(@{ id = 'UNKNOWN_SUITE_001'; description = 'unknown test suite must not be skipped'; expected_valid = $true }) } |
                                ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $unknownFixturePath -Encoding utf8
                            $childOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $MyInvocation.MyCommand.Path `
                                -FixtureRoot $tempRoot -FixturePattern 'unknown-suite.json' 2>&1)
                            $childExit = $LASTEXITCODE
                            $childText = $childOutput -join ' '
                            if ($childExit -eq 1 -and $childText -match 'No handler registered for unknown-suite\.json' -and $childText -match '1 failed') {
                                $casePassed = $true
                            } else { $errorMsg = "Unknown fixture suite did not fail closed: exit=$childExit output=$childText" }
                        } finally {
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                            $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-unknown-suite-*') {
                                throw "Refusing unsafe unknown-suite fixture cleanup path: $canonicalTemp"
                            }
                            if (Test-Path -LiteralPath $canonicalTemp) { [System.IO.Directory]::Delete($canonicalTemp, $true) }
                        }
                    } elseif ($case.id -eq 'DISPATCH_002_ZERO_SELECTION_FAILS') {
                        $childOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $MyInvocation.MyCommand.Path `
                            -FixturePattern 'floors.json' -SpecificCase 'DISPATCH_NO_SUCH_CASE' 2>&1)
                        $childExit = $LASTEXITCODE
                        $childText = $childOutput -join ' '
                        if ($childExit -eq 1 -and $childText -match 'Zero test cases were selected or executed') { $casePassed = $true }
                        else { $errorMsg = "Zero-selected-case invocation did not fail closed: exit=$childExit output=$childText" }
                    } else {
                        $errorMsg = "Unknown dispatcher self-test '$($case.id)'"
                    }
                }
                "accepted-baseline-resolution.json" {
                    $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-baseline-resolution-' + [guid]::NewGuid().ToString('N'))
                    $evidenceRoot = Join-Path $tempRoot 'evidence'
                    $baselineRoot = Join-Path $evidenceRoot 'runs/accepted'
                    $candidateRoot = Join-Path $tempRoot 'candidate'
                    $target = 'b' * 40
                    $baselineSource = $target
                    if ($case.mutation -eq 'target') { $target = 'c' * 40 }
                    if ($case.mutation -like 'promoted*') { $target = 'd' * 40; $baselineSource = 'b' * 40 }
                    if ($case.mutation -like 'transformed*') { $target = 'd' * 40; $baselineSource = 'b' * 40 }
                    New-Item -ItemType Directory -Path (Join-Path $evidenceRoot 'baselines'),$baselineRoot,$candidateRoot -Force | Out-Null
                    try {
                        $baselineRun = '00000000-0000-4000-8000-000000000901'
                        [System.IO.File]::WriteAllText((Join-Path $baselineRoot 'payload.txt'), 'accepted baseline fixture', [System.Text.UTF8Encoding]::new($false))
                        $baselineTree = if ($case.mutation -like 'promoted*') { 'e' * 40 } elseif ($case.mutation -like 'transformed*') { 'f' * 40 } else { $null }
                        $baselineGit = [PSCustomObject]@{ source_commit = $baselineSource; source_tree = $baselineTree }
                        $baselineManifest = [PSCustomObject]@{ run_id = $baselineRun; purpose = 'Comparison'; git = $baselineGit; artifacts = @() }
                        if ($case.mutation -like 'transformed*') {
                            $targetTree = 'e' * 40
                            $transform = [PSCustomObject]@{
                                schema_version = '1.0'; method = 'SingleAgpVersionCatalogUpgrade'; from_agp = '9.4.1'; to_agp = '9.5.1'
                                procedure = 'One-line version catalog change from AGP 9.4.1 to 9.5.1'; git_version = '2.51.0'; powershell_version = '7.5.4'
                                changed_path = 'gradle/libs.versions.toml'; original_commit = $target; tested_commit = $baselineSource
                                original_tree = $targetTree; tested_tree = $baselineTree
                                original_file_sha256 = '1' * 64; tested_file_sha256 = '2' * 64; diff_sha256 = '3' * 64; record_sha256 = ''
                            }
                            $transform.record_sha256 = Get-TargetTransformRecordDigest -Record $transform
                            $baselineGit | Add-Member -MemberType NoteProperty -Name target_commit -Value $target -Force
                            $baselineGit | Add-Member -MemberType NoteProperty -Name tested_tree -Value $baselineTree -Force
                            $baselineGit | Add-Member -MemberType NoteProperty -Name original_target_commit -Value $target -Force
                            $baselineGit | Add-Member -MemberType NoteProperty -Name original_target_tree -Value $targetTree -Force
                            $baselineGit | Add-Member -MemberType NoteProperty -Name target_transform -Value $transform -Force
                            $baselineManifest | Add-Member -MemberType NoteProperty -Name toolchain -Value ([PSCustomObject]@{ android_gradle_plugin = '9.5.1' }) -Force
                            $resolution = "Root project 'Chimali'`nclasspath`n+--- com.android.application:com.android.application.gradle.plugin:9.5.1`n|    \--- com.android.tools.build:gradle:9.5.1`n"
                            $resolutionPath = Join-Path $baselineRoot 'toolchain-resolution.txt'
                            [System.IO.File]::WriteAllText($resolutionPath, $resolution, [System.Text.UTF8Encoding]::new($false))
                            $baselineManifest.artifacts = @([PSCustomObject]@{ path = 'toolchain-resolution.txt'; sha256 = Get-FileSha256 -Path $resolutionPath })
                        }
                        $baselineManifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $baselineRoot 'manifest.json') -Encoding utf8
                        $bundleDigest = Get-CoverageBundleDigest -BundlePath $baselineRoot
                        $indexTarget = if ($case.mutation -eq 'target') { 'd' * 40 } else { $target }
                        $index = [PSCustomObject]@{
                            provenance = if ($case.mutation -like 'promoted*') { 'ArchivedAcceptedRun' } elseif ($case.mutation -like 'transformed*') { 'TransformedTargetComparison' } else { 'MeasuredAcceptedTarget' }
                            target_commit = $indexTarget
                            tested_commit = if ($case.mutation -like 'promoted*' -or $case.mutation -like 'transformed*') { if ($case.mutation -eq 'promoted-identity') { 'f' * 40 } else { $baselineSource } } else { $null }
                            integrated_commit = if ($case.mutation -like 'promoted*') { $target } else { $null }
                            tested_tree = if ($case.mutation -like 'promoted*' -or $case.mutation -like 'transformed*') { $baselineTree } else { $null }
                            target_tree = if ($case.mutation -like 'promoted-tree') { 'f' * 40 } elseif ($case.mutation -like 'promoted*') { $baselineTree } elseif ($case.mutation -like 'transformed*') { 'e' * 40 } else { $null }
                            run_id = $baselineRun
                            bundle_path = if ($case.mutation -eq 'traversal') { '../escape' } else { 'runs/accepted' }
                            bundle_digest = if ($case.mutation -eq 'digest') { 'f' * 64 } else { $bundleDigest }
                            transform_record_digest = if ($case.mutation -like 'transformed*') { $transform.record_sha256 } else { $null }
                            refresh_method = if ($case.mutation -like 'transformed*') { 'OwnerReviewedAgp951TransformedTargetRefresh' } else { $null }
                        }
                        if ($case.mutation -like 'transformed*') {
                            New-Item -ItemType Directory -Path (Join-Path $evidenceRoot "assessments/$baselineRun") -Force | Out-Null
                            $refreshRecord = [PSCustomObject]@{
                                review_type = 'AcceptedTargetRefresh'; refresh_method = 'OwnerReviewedAgp951TransformedTargetRefresh'
                                target_commit = $target; target_tree = ('e' * 40); tested_tree = $baselineTree; transform_record_digest = $transform.record_sha256
                            }
                            $refreshRecordPath = Join-Path $evidenceRoot "assessments/$baselineRun/target-refresh-acceptance.json"
                            $refreshRecord | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $refreshRecordPath -Encoding utf8
                            $index | Add-Member -MemberType NoteProperty -Name refresh_record_path -Value "assessments/$baselineRun/target-refresh-acceptance.json" -Force
                            $index | Add-Member -MemberType NoteProperty -Name refresh_record_digest -Value (Get-FileSha256 -Path $refreshRecordPath) -Force
                            if ($case.mutation -eq 'transformed-digest') { $index.transform_record_digest = '4' * 64 }
                        }
                        $indexPath = Join-Path (Join-Path $evidenceRoot 'baselines') 'current.json'
                        $index | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $indexPath -Encoding utf8
                        $changedPaths = Join-Path $candidateRoot 'changed-paths.txt'
                        [System.IO.File]::WriteAllText($changedPaths, "core/domain/src/commonMain/kotlin/Changed.kt`n", [System.Text.UTF8Encoding]::new($false))
                        $candidateArtifacts = if ($case.mutation -eq 'changed-paths') { @() } else { @([PSCustomObject]@{ path = 'changed-paths.txt'; sha256 = Get-FileSha256 -Path $changedPaths }) }
                        $candidateManifest = [PSCustomObject]@{ run_id = '00000000-0000-4000-8000-000000000902'; purpose = 'Candidate'; git = [PSCustomObject]@{ source_commit = ('a' * 40); target_commit = $target }; artifacts = $candidateArtifacts }
                        $candidateManifest | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $candidateRoot 'manifest.json') -Encoding utf8
                        $resolver = Join-Path $ScriptDir 'resolve-accepted-baseline.ps1'
                        $resolverArguments = @('-EvidenceRoot', $evidenceRoot, '-CandidateBundle', $candidateRoot, '-ExpectedTargetCommit', $target)
                        if ($case.mutation -like 'transformed*') { $resolverArguments += '-ComparisonOnlyTransformedTarget' }
                        $resolverOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $resolver @resolverArguments 2>&1)
                        $resolverExit = $LASTEXITCODE
                        if ($case.expected_valid) {
                            $resolved = ($resolverOutput -join "`n") | ConvertFrom-Json -ErrorAction Stop
                            if ($resolverExit -eq 0 -and $resolved.run_id -ceq $baselineRun -and $resolved.target_commit -ceq $target -and
                                ([bool]$resolved.comparison_only -eq ($case.mutation -like 'transformed*')) -and
                                ([string]$resolved.provenance -ceq [string]$index.provenance) -and
                                [System.IO.Path]::GetFullPath($resolved.comparison_bundle) -ceq [System.IO.Path]::GetFullPath($baselineRoot) -and
                                [System.IO.Path]::GetFullPath($resolved.accepted_baseline_index) -ceq [System.IO.Path]::GetFullPath($indexPath) -and
                                [System.IO.Path]::GetFullPath($resolved.changed_paths) -ceq [System.IO.Path]::GetFullPath($changedPaths)) { $casePassed = $true }
                            else { $errorMsg = "Valid baseline resolution returned unexpected output: exit=$resolverExit output=$($resolverOutput -join ' ')" }
                        } elseif ($resolverExit -eq 2 -and ($resolverOutput -join ' ') -match [regex]::Escape([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected resolver rejection '$($case.expected_error)'; exit=$resolverExit output=$($resolverOutput -join ' ')" }
                    } finally {
                        if (Test-Path -LiteralPath $tempRoot) { Remove-Item -LiteralPath $tempRoot -Recurse -Force }
                    }
                }
                "integration-wrapper.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-integration-wrapper-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline integration wrapper case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "cli-exit-taxonomy.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-cli-exit-taxonomy-fixture.ps1'
                    $repositoryRoot = [System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))
                    $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript `
                        -RepositoryRoot $repositoryRoot -Case ([string]$case.id) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Production CLI exit taxonomy case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "report-lifecycle.json" {
                    if ($case.id -eq 'REPORT_002_FAILED_VERIFICATION_REMAINS_UNVERIFIED') {
                        $fixtureScript = Join-Path $FixturesDir 'run-report-lifecycle-fixture.ps1'
                        $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Production reporter lifecycle case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                        break
                    }
                    if ($case.id -eq 'REPORT_003_STALE_LIVE_TARGET_PUBLISHES_FAILURE') {
                        $fixtureScript = Join-Path $FixturesDir 'run-report-stale-live-fixture.ps1'
                        $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Production reporter stale-target case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                        break
                    }
                    $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-report-lifecycle-' + [guid]::NewGuid().ToString('N'))
                    $bundle = Join-Path $tempRoot 'run'
                    $runId = '00000000-0000-4000-8000-000000000123'
                    $assessmentDir = Join-Path (Join-Path $tempRoot 'assessments') $runId
                    New-Item -ItemType Directory -Path $bundle -Force | Out-Null
                    New-Item -ItemType Directory -Path $assessmentDir -Force | Out-Null
                    try {
                        $head = 'a' * 40
                        $base = 'b' * 40
                        $manifest = [PSCustomObject]@{ run_id = $runId; purpose = 'Candidate'; git = [PSCustomObject]@{ source_commit = $head; target_commit = $base } }
                        $manifest | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $bundle 'manifest.json') -Encoding utf8
                        $decisionPath = Join-Path $assessmentDir 'decision.json'
                        $staleDecision = '{"overall_passed":true,"run_id":"stale"}'
                        [System.IO.File]::WriteAllText($decisionPath, $staleDecision, [System.Text.UTF8Encoding]::new($false))
                        $reportScript = Join-Path $ScriptDir 'report.ps1'
                        $reportOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $reportScript -RunBundle $bundle -Repository 'octaviordz/chimali' -HeadSha $head -BaseSha $base -DryRun 2>&1)
                        $reportExit = $LASTEXITCODE
                        $retainedDecision = [System.IO.File]::ReadAllText($decisionPath)
                        if ($reportExit -eq 3 -and $retainedDecision -ceq $staleDecision -and (($reportOutput -join ' ') -match 'Refusing to reuse an existing assessment')) { $casePassed = $true }
                        else { $errorMsg = "Expected stale assessment rejection with exit 3 and no overwrite; exit=$reportExit, output=$($reportOutput -join ' '), decision=$retainedDecision" }
                    } finally {
                        $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                        $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                        if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-report-lifecycle-*') { throw "Refusing to remove unexpected report fixture path: $canonicalTemp" }
                        [System.IO.Directory]::Delete($canonicalTemp, $true)
                    }
                }
                "publisher-lifecycle.json" {
                    if ($case.id -eq 'PUBLISH_001_FORGED_PASSING_ASSESSMENT_REJECTED') {
                        $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-publisher-lifecycle-' + [guid]::NewGuid().ToString('N'))
                        $bundle = Join-Path $tempRoot 'run'
                        $baseline = Join-Path $tempRoot 'baseline'
                        New-Item -ItemType Directory -Path $bundle -Force | Out-Null
                        New-Item -ItemType Directory -Path $baseline -Force | Out-Null
                        try {
                        $runId = '00000000-0000-4000-8000-000000000321'
                        $head = 'a' * 40; $base = 'b' * 40; $tree = 'c' * 40
                        $manifest = [PSCustomObject]@{ run_id = $runId; purpose = 'Candidate'; git = [PSCustomObject]@{ source_commit = $head; target_commit = $base; source_tree = $tree } }
                        $manifestPath = Join-Path $bundle 'manifest.json'
                        $manifest | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $manifestPath -Encoding utf8
                        $manifestDigest = Get-FileSha256 -Path $manifestPath
                        $changedPathsPath = Join-Path $bundle 'changed-paths.txt'
                        [System.IO.File]::WriteAllText($changedPathsPath, '', [System.Text.UTF8Encoding]::new($false))
                        $assessmentPath = Join-Path $tempRoot 'forged-decision.json'
                        $assessment = [PSCustomObject]@{ run_id = $runId; overall_passed = $true; manifest_digest = $manifestDigest; decisions = [PSCustomObject]@{ collection = 'Complete'; tests = 'Passed'; floors = 'Passed'; comparison_compatibility = 'Compatible'; regression = 'Passed' } }
                        $assessment | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $assessmentPath -Encoding utf8
                        $eventPath = Join-Path $tempRoot 'forged-integration-event.json'
                        $event = [PSCustomObject]@{ event_type = 'pull_request'; merged = $true; repository = 'octaviordz/chimali'; head_sha = $head; base_sha = $base; integration_commit = ('d' * 40); integration_tree = $tree }
                        $event | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $eventPath -Encoding utf8
                        $indexPath = Join-Path $tempRoot 'current.json'
                        '{}' | Set-Content -LiteralPath $indexPath -Encoding utf8
                        $receiptPath = Join-Path $tempRoot 'publication-receipt.json'
                        $publishScript = Join-Path $ScriptDir 'publish.ps1'
                        $publishOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $publishScript -RunBundle $bundle -OutputReceiptPath $receiptPath -PromoteAsAcceptedTarget -IntegratedCommit ('d' * 40) -IntegratedTree $tree -AssessmentPath $assessmentPath -IntegrationEventPath $eventPath -ExpectedRepository 'octaviordz/chimali' -ExpectedHeadSha $head -ExpectedBaseSha $base -ComparisonBundle $baseline -AcceptedBaselineIndexPath $indexPath -ChangedPathsFile $changedPathsPath 2>&1)
                        $publishExit = $LASTEXITCODE
                        $outputText = $publishOutput -join ' '
                        $failureReceipt = if (Test-Path -LiteralPath $receiptPath -PathType Leaf) { Get-Content -LiteralPath $receiptPath -Raw | ConvertFrom-Json } else { $null }
                        $expectedBundleDigest = Get-CoverageBundleDigest -BundlePath $bundle
                        if ($publishExit -ne 0 -and $outputText -match 'Independent trusted verification did not pass' -and
                            $outputText -notmatch 'CHIMALI_COVERAGE_PUBLISH_TOKEN is required' -and
                            $failureReceipt.status -ceq 'Failed' -and $failureReceipt.retrievable -eq $false -and
                            $failureReceipt.run_id -ceq $runId -and $failureReceipt.manifest_digest -ceq $manifestDigest -and
                            $failureReceipt.bundle_digest -ceq $expectedBundleDigest -and
                            $failureReceipt.verification_decision.run_id -ceq $runId -and $failureReceipt.verification_decision.overall_passed -eq $false -and
                            $failureReceipt.verification_exit_code -ne 0) { $casePassed = $true }
                        else { $errorMsg = "Expected real trusted-verifier rejection to retain a Failed receipt bound to run/manifest/bundle; exit=$publishExit, receipt=$($failureReceipt | ConvertTo-Json -Compress -Depth 5), output=$outputText" }
                        } finally {
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                            $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-publisher-lifecycle-*') { throw "Refusing to remove unexpected publisher fixture path: $canonicalTemp" }
                            [System.IO.Directory]::Delete($canonicalTemp, $true)
                        }
                    } elseif ($case.id -eq 'PUBLISH_002_LOCAL_ARCHIVE_READBACK_SUCCESS') {
                        $fixtureScript = Join-Path $FixturesDir 'run-publisher-local-fixture.ps1'
                        $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Local publisher production fixture failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                    } elseif ($case.id -in @('PUBLISH_004_ARCHIVE_PUSH_FAILURE_REMAINS_FAILED', 'PUBLISH_005_REMOTE_READBACK_FAILURE_REMAINS_FAILED', 'PUBLISH_006_REMOTE_UNAVAILABLE_RETAINS_FAILURE', 'PUBLISH_007_ARCHIVE_COMMIT_FAILURE_RETAINS_FAILURE')) {
                        $fixtureScript = Join-Path $FixturesDir 'run-publisher-local-fixture.ps1'
                        $mode = switch ($case.id) {
                            'PUBLISH_004_ARCHIVE_PUSH_FAILURE_REMAINS_FAILED' { 'push-failure' }
                            'PUBLISH_005_REMOTE_READBACK_FAILURE_REMAINS_FAILED' { 'readback-failure' }
                            'PUBLISH_006_REMOTE_UNAVAILABLE_RETAINS_FAILURE' { 'remote-unavailable' }
                            'PUBLISH_007_ARCHIVE_COMMIT_FAILURE_RETAINS_FAILURE' { 'commit-failure' }
                        }
                        $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) -Mode $mode 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Production publisher failure lifecycle ($mode) failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                    } elseif ($case.id -in @('PUBLISH_008_VALID_PROMOTION_ADVANCES_INDEX', 'PUBLISH_009_UNSUPPORTED_EVENT_REJECTED_BEFORE_ARCHIVE', 'PUBLISH_010_STALE_BASE_REJECTED_BEFORE_ARCHIVE', 'PUBLISH_011_TARGET_PUSH_PROMOTION', 'PUBLISH_012_HISTORICAL_ARCHIVE_BYTES_AND_REF_PRESERVED')) {
                        $fixtureScript = Join-Path $FixturesDir 'run-publisher-promotion-fixture.ps1'
                        $mode = switch ($case.id) {
                            'PUBLISH_008_VALID_PROMOTION_ADVANCES_INDEX' { 'success' }
                            'PUBLISH_009_UNSUPPORTED_EVENT_REJECTED_BEFORE_ARCHIVE' { 'unsupported-event' }
                            'PUBLISH_010_STALE_BASE_REJECTED_BEFORE_ARCHIVE' { 'stale-base' }
                            'PUBLISH_011_TARGET_PUSH_PROMOTION' { 'target-push' }
                            'PUBLISH_012_HISTORICAL_ARCHIVE_BYTES_AND_REF_PRESERVED' { 'success' }
                        }
                        $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) -Mode $mode 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Production promotion lifecycle ($mode) failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                    } elseif ($case.id -in @('PUBLISH_013_OWNER_REVIEWED_SAME_TREE_REFRESH', 'PUBLISH_014_CONCURRENT_REFRESH_INDEX_ADVANCE_REJECTED', 'PUBLISH_016_TRANSFORMED_TARGET_REVIEW_AND_PUBLICATION', 'PUBLISH_017_TRANSFORMED_PREDECESSOR_REFRESH')) {
                        $fixtureScript = Join-Path $FixturesDir 'run-publisher-target-refresh-fixture.ps1'
                        $mode = switch ($case.id) {
                            'PUBLISH_013_OWNER_REVIEWED_SAME_TREE_REFRESH' { 'success' }
                            'PUBLISH_014_CONCURRENT_REFRESH_INDEX_ADVANCE_REJECTED' { 'stale-archive-index' }
                            'PUBLISH_016_TRANSFORMED_TARGET_REVIEW_AND_PUBLICATION' { 'transformed-success' }
                            'PUBLISH_017_TRANSFORMED_PREDECESSOR_REFRESH' { 'transformed-predecessor-success' }
                        }
                        $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript `
                            -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) -Mode $mode 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Production same-tree target refresh lifecycle ($mode) failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                    } elseif ($case.id -eq 'PUBLISH_015_TRANSFORMED_EVIDENCE_REJECTED_ORDINARY_PROMOTION') {
                        $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-transformed-promotion-rejection-' + [guid]::NewGuid().ToString('N'))
                        $bundle = Join-Path $tempRoot 'bundle'
                        $receipt = Join-Path $tempRoot 'receipt.json'
                        New-Item -ItemType Directory -Path $bundle -Force | Out-Null
                        try {
                            $manifest = [PSCustomObject]@{ run_id = '00000000-0000-4000-8000-000000000699'; purpose = 'Comparison'; git = [PSCustomObject]@{ target_transform = [PSCustomObject]@{} } }
                            $manifest | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $bundle 'manifest.json') -Encoding utf8
                            $output = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $ScriptDir 'publish.ps1') -RunBundle $bundle -OutputReceiptPath $receipt 2>&1)
                            if ($LASTEXITCODE -eq 3 -and -not (Test-Path -LiteralPath $receipt) -and ($output -join ' ') -match 'comparison-only') { $casePassed = $true }
                            else { $errorMsg = "Transformed evidence was not rejected at ordinary publisher entry: exit=$LASTEXITCODE receipt=$(Test-Path $receipt) output=$($output -join ' ')" }
                        } finally {
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                            $tempRootPath = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\','/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $tempRootPath -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-transformed-promotion-rejection-*') { throw 'Refusing to remove unexpected transformed-promotion fixture path.' }
                            if (Test-Path -LiteralPath $canonicalTemp) { [System.IO.Directory]::Delete($canonicalTemp,$true) }
                        }
                    } elseif ($case.id -eq 'PUBLISH_003_INCOMPLETE_PROMOTION_INPUTS_REJECTED') {
                        $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-publisher-promotion-inputs-' + [guid]::NewGuid().ToString('N'))
                        $bundle = Join-Path $tempRoot 'run'
                        $receiptPath = Join-Path $tempRoot 'publication-receipt.json'
                        New-Item -ItemType Directory -Path $bundle -Force | Out-Null
                        try {
                            $manifest = [PSCustomObject]@{ run_id = '00000000-0000-4000-8000-000000000322'; purpose = 'Candidate'; git = [PSCustomObject]@{ source_commit = ('a' * 40); source_tree = ('b' * 40) } }
                            $manifest | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $bundle 'manifest.json') -Encoding utf8
                            $publishOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $ScriptDir 'publish.ps1') -RunBundle $bundle -OutputReceiptPath $receiptPath -PromoteAsAcceptedTarget 2>&1)
                            $publishExit = $LASTEXITCODE
                            $outputText = $publishOutput -join ' '
                            if ($publishExit -eq 3 -and $outputText -match 'Promotion requires an assessment' -and -not (Test-Path -LiteralPath $receiptPath)) { $casePassed = $true }
                            else { $errorMsg = "Expected incomplete promotion request to fail before creating a receipt; exit=$publishExit, receiptExists=$(Test-Path -LiteralPath $receiptPath), output=$outputText" }
                        } finally {
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                            $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-publisher-promotion-inputs-*') { throw "Refusing unsafe publisher fixture cleanup target: $canonicalTemp" }
                            if (Test-Path -LiteralPath $canonicalTemp) { [System.IO.Directory]::Delete($canonicalTemp, $true) }
                        }
                    } else {
                        $errorMsg = "No production fixture implementation for publisher case '$($case.id)'"
                    }
                }
                "pre-push-hook.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-pre-push-hook-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Offline pre-push hook case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "report-counters.json" {
                    try {
                        $xml = [System.Xml.XmlDocument]::new()
                        $xml.LoadXml([string]$case.xml)
                        $metrics = Get-ReportLevelCoverageCounters -XmlDocument $xml -Scope 'Fixture' -RequireNonzeroInstructions
                        if ($case.expected_error) { $errorMsg = "Expected report error '$($case.expected_error)' but parsing succeeded" }
                        elseif ($metrics.instruction.covered.ToString() -ceq [string]$case.expected_instruction_covered -and
                            $metrics.instruction.missed.ToString() -ceq [string]$case.expected_instruction_missed -and
                            $metrics.branch.covered.ToString() -ceq [string]$case.expected_branch_covered -and
                            $metrics.branch.missed.ToString() -ceq [string]$case.expected_branch_missed) { $casePassed = $true }
                        else { $errorMsg = 'Parsed report counters did not match expected exact values' }
                    } catch {
                        if ($case.expected_error -and $_.Exception.Message -like "*$($case.expected_error)*") { $casePassed = $true }
                        else { $errorMsg = "Unexpected report error: $($_.Exception.Message)" }
                    }
                }
                "module-report-evidence.json" {
                    try {
                        $xml = [System.Xml.XmlDocument]::new()
                        $xml.LoadXml([string]$case.xml)
                        $inventoryModule = [PSCustomObject]@{ module_path = ':core:common'; retained_classes = @([PSCustomObject]@{ class_id = 'fixture.Class'; sha256 = ('b' * 64) }); class_inventory_digest = '' }
                        $inventoryModule.class_inventory_digest = (Get-ProductionClassInventoryDigest -InventoryModule $inventoryModule).Digest
                        $counterModule = [PSCustomObject]@{
                            module_path = ':core:common'; report_digest = ('a' * 64); class_inventory_digest = $inventoryModule.class_inventory_digest
                            instruction = [PSCustomObject]@{ covered = 60; missed = 40; total = 100 }
                            branch = [PSCustomObject]@{ covered = 7; missed = 3; total = 10 }
                        }
                        $evidence = Test-ModuleReportCounterEvidence -XmlDocument $xml -InventoryModule $inventoryModule -CounterModule $counterModule `
                            -InventoryDigest ('c' * 64) -ExpectedInventoryDigest ('c' * 64) -AnalyzerIdentity 'jacoco-0.8.15' -ReportDigest ('a' * 64) -Label 'Fixture'
                        if ($evidence.IsValid -eq [bool]$case.expected_valid) {
                            if (-not $case.expected_error -or (($evidence.Errors -join '; ').Contains([string]$case.expected_error))) { $casePassed = $true }
                            else { $errorMsg = "Expected report evidence error '$($case.expected_error)', got $($evidence.Errors -join '; ')" }
                        } else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($evidence.IsValid): $($evidence.Errors -join '; ')" }
                    } catch { $errorMsg = "Unexpected module report evidence exception: $_" }
                }
                "big-integers.json" {
                    try {
                        $actual = ConvertTo-CoverageBigInteger -Value $case.value -Label $case.label
                        if ($case.expected_error) { $errorMsg = "Expected conversion error '$($case.expected_error)' but conversion succeeded" }
                        elseif ($actual.ToString([Globalization.CultureInfo]::InvariantCulture) -ceq [string]$case.expected_value) { $casePassed = $true }
                        else { $errorMsg = "Expected $($case.expected_value), got $actual" }
                    } catch {
                        if ($case.expected_error -and $_.Exception.Message -like "*$($case.expected_error)*") { $casePassed = $true }
                        else { $errorMsg = "Unexpected conversion error: $($_.Exception.Message)" }
                    }
                }
                "json-strictness.json" {
                    $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-json-strictness-' + [guid]::NewGuid().ToString('N'))
                    New-Item -ItemType Directory -Path $tempRoot -Force | Out-Null
                    try {
                        $jsonPath = Join-Path $tempRoot 'input.json'
                        [System.IO.File]::WriteAllText($jsonPath, [string]$case.raw_json, [System.Text.UTF8Encoding]::new($false))
                        try {
                            $parsedJson = Read-SafeJson -Path $jsonPath
                            if ($case.expected_error) {
                                $errorMsg = "Expected strict JSON rejection '$($case.expected_error)', but parsing succeeded"
                            } elseif ([string]$parsedJson.value -ceq [string]$case.expected_value) {
                                $casePassed = $true
                            } else {
                                $errorMsg = "Expected parsed value '$($case.expected_value)', got '$($parsedJson.value)'"
                            }
                        } catch {
                            if ($case.expected_error -and $_.Exception.Message -like "*$($case.expected_error)*") { $casePassed = $true }
                            else { $errorMsg = "Unexpected strict JSON error: $($_.Exception.Message)" }
                        }
                    } finally {
                        $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                        $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                        if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-json-strictness-*') { throw "Refusing to remove unexpected JSON fixture path: $canonicalTemp" }
                        [System.IO.Directory]::Delete($canonicalTemp, $true)
                    }
                }
                "device-capabilities.json" {
                    $capabilityEval = Test-DeviceCapabilities -Policy $case.policy -ApiLevel ([string]$case.api_level) -Abi ([string]$case.abi)
                    if ($case.expected_valid) {
                        if ($capabilityEval.IsValid) { $casePassed = $true }
                        else { $errorMsg = "Expected supported device, got errors: $($capabilityEval.Errors -join '; ')" }
                    } elseif (-not $capabilityEval.IsValid) {
                        if ($case.expected_error) {
                            $matched = $capabilityEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                            if ($matched) { $casePassed = $true }
                            else { $errorMsg = "Expected error matching '$($case.expected_error)', got: $($capabilityEval.Errors -join '; ')" }
                        } else { $casePassed = $true }
                    } else { $errorMsg = 'Expected unsupported device, but capability validation succeeded' }
                }
                "schema.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    if ($case.junit_mutation -or $case.workload_mutation) {
                        $validTemplate = @($content.cases | Where-Object { $_.id -eq 'SCHEMA_001_VALID_INITIAL' })[0].manifest
                        $manifestToValidate = $validTemplate | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                    } elseif ($case.transformed_target) {
                        $validTemplate = @($content.cases | Where-Object { $_.id -eq 'SCHEMA_001_VALID_INITIAL' })[0].manifest
                        $manifestToValidate = $validTemplate | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                    } else {
                        $manifestToValidate = $case.manifest | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                    }
                    if ($case.transformed_target) {
                        $manifestToValidate.purpose = 'Comparison'
                        $originalCommit = 'a' * 40; $testedCommit = 'b' * 40; $originalTree = 'c' * 40; $testedTree = 'd' * 40
                        $manifestToValidate.git.source_commit = $testedCommit; $manifestToValidate.git.source_tree = $testedTree
                        $manifestToValidate.git | Add-Member -Force -MemberType NoteProperty -Name target_commit -Value $originalCommit
                        foreach ($evidence in $manifestToValidate.evidence_records) { $evidence.revision = $testedCommit }
                        $manifestToValidate.git | Add-Member -Force -MemberType NoteProperty -Name original_target_commit -Value $originalCommit
                        $manifestToValidate.git | Add-Member -Force -MemberType NoteProperty -Name original_target_tree -Value $originalTree
                        $manifestToValidate.git | Add-Member -Force -MemberType NoteProperty -Name tested_tree -Value $testedTree
                        $transform = [PSCustomObject]@{
                            schema_version = '1.0'; method = 'SingleAgpVersionCatalogUpgrade'; from_agp = '9.4.1'; to_agp = '9.5.1'
                            procedure = 'One-line version catalog change from AGP 9.4.1 to 9.5.1'; git_version = '2.51.0'; powershell_version = '7.5.4'
                            changed_path = 'gradle/libs.versions.toml'; original_commit = $originalCommit; tested_commit = $testedCommit
                            original_tree = $originalTree; tested_tree = $testedTree; original_file_sha256 = '1' * 64
                            tested_file_sha256 = '2' * 64; diff_sha256 = '3' * 64; record_sha256 = ''
                        }
                        $transform.record_sha256 = Get-TargetTransformRecordDigest -Record $transform
                        if ($case.transformed_target -eq 'altered-digest') { $transform.diff_sha256 = '0' * 64 }
                        $manifestToValidate.git | Add-Member -Force -MemberType NoteProperty -Name target_transform -Value $transform
                        $manifestToValidate.toolchain.android_gradle_plugin = '9.5.1'
                        $manifestToValidate.toolchain | Add-Member -Force -MemberType NoteProperty -Name android_gradle_plugin_resolution_artifact -Value 'toolchain-resolution.txt'
                        $manifestToValidate.artifacts += [PSCustomObject]@{ path = 'toolchain-resolution.txt'; sha256 = '4' * 64 }
                    }
                    if ($manifestToValidate.toolchain) {
                        $manifestToValidate.toolchain | Add-Member -Force -NotePropertyName runtime -NotePropertyValue (New-FixtureMeasurementRuntime -Policy $coveragePolicy)
                        $manifestToValidate.toolchain.java = '21.0.7+9'
                    }
                    $trustedHarnessRoot = $null
                    if ($case.collection_error_mutation) {
                        $validTemplate = @($content.cases | Where-Object { $_.id -eq 'SCHEMA_001_VALID_INITIAL' })[0].manifest
                        $manifestToValidate = $validTemplate | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                        $manifestToValidate.decisions.collection = 'Incomplete'
                        switch ([string]$case.collection_error_mutation) {
                            'missing' { $manifestToValidate.PSObject.Properties.Remove('collection_errors') }
                            'empty' { $manifestToValidate | Add-Member -Force -NotePropertyName collection_errors -NotePropertyValue @() }
                            'blank' { $manifestToValidate | Add-Member -Force -NotePropertyName collection_errors -NotePropertyValue @('  ') }
                            'wrong-type' { $manifestToValidate | Add-Member -Force -NotePropertyName collection_errors -NotePropertyValue 'a scalar error' }
                            'valid' { $manifestToValidate | Add-Member -Force -NotePropertyName collection_errors -NotePropertyValue @('Repository report counters disagree with canonical JaCoCo analysis') }
                        }
                    } elseif ($case.verify_trusted_harness) {
                        $validTemplate = @($content.cases | Where-Object { $_.id -eq 'SCHEMA_001_VALID_INITIAL' })[0].manifest
                        $manifestToValidate = $validTemplate | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                        $trustedHarnessRoot = [System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))
                        $actualHarnessHashes = [ordered]@{}
                        foreach ($harnessPath in @($coveragePolicy.harness_requirements.required_files)) {
                            $fullHarnessPath = Join-Path $trustedHarnessRoot $harnessPath.Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                            $actualHarnessHashes[$harnessPath] = Get-FileSha256 -Path $fullHarnessPath
                        }
                        $manifestToValidate.harness.file_sha256 = [PSCustomObject]$actualHarnessHashes
                        $manifestToValidate.toolchain | Add-Member -Force -NotePropertyName runtime -NotePropertyValue (New-FixtureMeasurementRuntime -Policy $coveragePolicy)
                        $manifestToValidate.toolchain.java = '21.0.7+9'
                        $manifestToValidate.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $manifestToValidate.toolchain -Device $manifestToValidate.device -HarnessFileDigests $manifestToValidate.harness.file_sha256
                        if ($case.tamper_trusted_harness) {
                            $firstHarnessPath = [string]$coveragePolicy.harness_requirements.required_files[0]
                            $manifestToValidate.harness.file_sha256.$firstHarnessPath = '0000000000000000000000000000000000000000000000000000000000000000'
                        }
                    }
                    if ($manifestToValidate.workload) {
                        $junitDirectoryByTask = @{
                            ':feature:fido2' = 'feature/fido2/build/outputs/androidTest-results/connected/androidMain'
                            ':core:common' = 'core/common/build/outputs/androidTest-results/connected/androidMain'
                            ':feature:settings' = 'feature/settings/build/outputs/androidTest-results/connected/debug'
                        }
                        $hostRecords = @()
                        $hostDirectoriesForArtifacts = @()
                        foreach ($modulePath in @($coveragePolicy.production_scope.variants.PSObject.Properties.Name)) {
                            $variant = [string]$coveragePolicy.production_scope.variants.$modulePath
                            $projectDirectory = $modulePath.TrimStart(':').Replace(':', '/')
                            foreach ($taskName in @($coveragePolicy.production_scope.compilations.$variant.test_tasks)) {
                                $directory = "$projectDirectory/build/test-results/$taskName"
                                $notApplicable = ($case.id -eq 'SCHEMA_018_VALID_APPROVED_NO_SOURCE_HOST_TASK' -and $modulePath -eq ':core:bluetooth') -or
                                    ($case.id -eq 'SCHEMA_019_INVALID_UNAPPROVED_HOST_SKIP' -and $modulePath -eq ':core:domain')
                                if (-not $notApplicable) { $hostDirectoriesForArtifacts += $directory }
                                $hostRecords += [PSCustomObject]@{
                                    task_path = "${modulePath}:$taskName"
                                    disposition = if ($notApplicable) { 'NotApplicable' } else { 'Applicable' }
                                    executed = -not $notApplicable; skipped = $notApplicable; failed = $false
                                    skip_message = if ($notApplicable) { if ($case.id -eq 'SCHEMA_018_VALID_APPROVED_NO_SOURCE_HOST_TASK') { 'NO-SOURCE' } else { 'UP-TO-DATE' } } else { $null }
                                    test_scope_proof = if ($case.id -eq 'SCHEMA_018_VALID_APPROVED_NO_SOURCE_HOST_TASK' -and $modulePath -eq ':core:bluetooth') {
                                        [PSCustomObject]@{ task_path = "${modulePath}:$taskName"; gradle_no_source = $true; compiled_test_class_count = 0 }
                                    } else { $null }
                                    junit_xml_directory = if ($notApplicable) { $null } else { $directory }
                                }
                            }
                        }
                        switch ([string]$case.workload_mutation) {
                            'omit-bluetooth-host-task' {
                                $hostRecords = @($hostRecords | Where-Object { [string]$_.task_path -cne ':core:bluetooth:testDebugUnitTest' })
                            }
                            'omit-bluetooth-and-common-host-tasks' {
                                $hostRecords = @($hostRecords | Where-Object { [string]$_.task_path -cnotin @(':core:bluetooth:testDebugUnitTest', ':core:common:testAndroidHostTest') })
                            }
                        }
                        $hostDirectoriesForArtifacts = @($hostRecords | Where-Object { $_.disposition -eq 'Applicable' } | ForEach-Object { [string]$_.junit_xml_directory })
                        $manifestToValidate.workload.host_test_tasks = @($hostRecords)
                        $manifestToValidate.workload.required_device_tasks = @($coveragePolicy.required_workload.required_device_test_modules | ForEach-Object {
                            $excludedClasses = if ([string]$_ -eq ':feature:fido2') { @(@($coveragePolicy.required_workload.routine_device_test_exclusions.':feature:fido2' | ForEach-Object { [string]$_.class_name }) + @($coveragePolicy.required_workload.routine_device_test_class_exclusions.':feature:fido2' | ForEach-Object { [string]$_.class_name })) } else { @() }
                            [PSCustomObject]@{ module_path = [string]$_; task_path = "${_}:$($coveragePolicy.required_workload.device_test_tasks.$_)"; executed = $true; skipped = $false; failed = $false; excluded_test_classes = $excludedClasses; junit_xml_directory = $junitDirectoryByTask[[string]$_] }
                        })
                        $manifestToValidate.workload.optional_device_tasks = @($coveragePolicy.required_workload.optional_device_test_modules | ForEach-Object {
                            [PSCustomObject]@{ module_path = [string]$_; task_path = "${_}:$($coveragePolicy.required_workload.device_test_tasks.$_)"; executed = $true; skipped = $false; failed = $false; excluded_test_classes = @(); junit_xml_directory = 'app/build/outputs/androidTest-results/connected/shrunkDebug' }
                        })
                        $hostJUnitArtifact = 'reports/tests/core/domain/build/test-results/testAndroidHostTest/TEST-fixture.xml'
                        if ($null -ne $manifestToValidate.artifacts) {
                            $manifestToValidate.artifacts = @($manifestToValidate.artifacts | Where-Object { $_.path -notlike 'reports/tests/*.xml' })
                            $allDirectories = @($hostDirectoriesForArtifacts) + @($junitDirectoryByTask.Values) + @('app/build/outputs/androidTest-results/connected/shrunkDebug')
                            foreach ($directory in $allDirectories | Select-Object -Unique) {
                                $manifestToValidate.artifacts += [PSCustomObject]@{ path = "reports/tests/$directory/TEST-fixture.xml"; sha256 = ('f' * 64) }
                            }
                        }
                        foreach ($evidenceRecord in $manifestToValidate.evidence_records) {
                            if ([string]$evidenceRecord.artifact_link -like 'reports/tests/*') { $evidenceRecord.artifact_link = $hostJUnitArtifact }
                        }
                    }
                    switch ([string]$case.junit_mutation) {
                        'missing-host-directory' { $manifestToValidate.workload.host_test_tasks[0].PSObject.Properties.Remove('junit_xml_directory') }
                        'unowned-report' { $manifestToValidate.artifacts += [PSCustomObject]@{ path = 'reports/tests/feature/removed/build/test-results/testDebugUnitTest/TEST-stale.xml'; sha256 = ('e' * 64) } }
                        'missing-device-report' { $manifestToValidate.artifacts = @($manifestToValidate.artifacts | Where-Object { $_.path -notlike 'reports/tests/core/common/build/outputs/androidTest-results/*' }) }
                    }
                    if ($manifestToValidate.harness.file_sha256) {
                        foreach ($harnessPath in @($coveragePolicy.harness_requirements.required_files)) {
                            if ($null -eq $manifestToValidate.harness.file_sha256.PSObject.Properties[$harnessPath]) {
                                $manifestToValidate.harness.file_sha256 | Add-Member -NotePropertyName $harnessPath -NotePropertyValue ('f' * 64)
                            }
                        }
                    }
                    if ($case.expected_valid -and $manifestToValidate.harness.file_sha256) {
                        if ($manifestToValidate.toolchain) {
                            $manifestToValidate.toolchain | Add-Member -Force -NotePropertyName runtime -NotePropertyValue (New-FixtureMeasurementRuntime -Policy $coveragePolicy)
                            $manifestToValidate.toolchain.java = '21.0.7+9'
                        }
                    }
                    if ($case.workload_mutation) {
                        $excludedTaskPrefixes = if ($case.workload_mutation -eq 'omit-bluetooth-and-common-host-tasks') { @(':core:bluetooth:', ':core:common:') } else { @(':core:bluetooth:') }
                        $runtime = $manifestToValidate.toolchain.runtime
                        foreach ($runtimeCollection in @('java_compilers', 'kotlin_compilers', 'host_test_jvms')) {
                            $runtime.$runtimeCollection = @($runtime.$runtimeCollection | Where-Object {
                                $taskPath = [string]$_.task_path
                                $matchesExcluded = @($excludedTaskPrefixes | Where-Object { $taskPath.StartsWith($_, [System.StringComparison]::Ordinal) }).Count -gt 0
                                -not $matchesExcluded
                            })
                        }
                    }
                    if ($case.expected_valid -and $manifestToValidate.harness.file_sha256) {
                        $manifestToValidate.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $manifestToValidate.toolchain -Device $manifestToValidate.device -HarnessFileDigests $manifestToValidate.harness.file_sha256
                    }
                    if ($manifestToValidate.suites) {
                        $syntheticSuites = @()
                        $suiteIndex = 0
                        $suiteTasks = @($manifestToValidate.workload.host_test_tasks | Where-Object { $_.disposition -eq 'Applicable' }) +
                            @($manifestToValidate.workload.required_device_tasks) + @($manifestToValidate.workload.optional_device_tasks)
                        foreach ($suiteTask in $suiteTasks) {
                            $root = ([string]$suiteTask.junit_xml_directory).Replace('\', '/').TrimEnd('/')
                            if ([string]::IsNullOrWhiteSpace($root)) { continue }
                            $suiteName = "fixture.task.$suiteIndex"
                            $syntheticSuites += [PSCustomObject]@{
                                suite_identity = "$root/TEST-fixture.xml|0|$suiteName"; suite_name = $suiteName
                                tests = 1; executed = 1; successful = 1; failed = 0; failures = 0; errors = 0; skipped = 0; required = $true
                            }
                            $suiteIndex++
                        }
                        $manifestToValidate.suites = @($syntheticSuites)
                    }
                    $validation = Test-ManifestSchema -Manifest $manifestToValidate -Policy $coveragePolicy -TrustedHarnessRoot $trustedHarnessRoot `
                        -ExcludedModulePaths @($case.excluded_module_paths)
                    if ($case.expected_valid) {
                        if ($validation.IsValid) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Expected valid, but got errors: $($validation.Errors -join '; ')"
                        }
                    } else {
                        if (-not $validation.IsValid) {
                            if ($case.expected_error) {
                                $matched = $validation.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) {
                                    $casePassed = $true
                                } else {
                                    $errorMsg = "Expected error matching '$($case.expected_error)', but got: $($validation.Errors -join '; ')"
                                }
                            } else {
                                $casePassed = $true
                            }
                        } else {
                            $errorMsg = "Expected invalid manifest, but validation succeeded"
                        }
                    }
                }
                "floors.json" {
                    try {
                        $eval = if ($case.counters.repository) {
                            Test-ExactFloorRatio -Covered $case.counters.repository.covered -Missed $case.counters.repository.missed -MinimumPercent 50
                        } else {
                            Test-CoverageFloors -Counters $case.counters -Policy $case.policy
                        }
                        if ($eval.Passed -eq $case.expected_pass) { $casePassed = $true }
                        else { $errorMsg = "Expected pass=$($case.expected_pass), got pass=$($eval.Passed). Reasons: $($eval.Reasons -join '; ')" }
                    } catch {
                        if ($case.expected_error -and $_.Exception.Message -like "*$($case.expected_error)*") { $casePassed = $true }
                        else { $errorMsg = "Unexpected counter validation error: $($_.Exception.Message)" }
                    }
                }
                "module-accounting.json" {
                    $moduleRecords = @($case.modules | ForEach-Object {
                        [PSCustomObject]@{
                            module_path = [string]$_.module_path
                            disposition = [string]$_.disposition
                            report_digest = [string]$_.report_digest
                            class_inventory_digest = [string]$_.class_inventory_digest
                            instruction = [PSCustomObject]@{ covered = $_.instruction.covered; missed = $_.instruction.missed; total = $_.instruction.total }
                            branch = [PSCustomObject]@{ covered = $_.branch.covered; missed = $_.branch.missed; total = $_.branch.total }
                        }
                    })
                    $validation = Test-ComparisonModuleAccounting -Modules $moduleRecords -RequiredModulePaths @([string]$case.required_module) -Label 'Fixture'
                    if ($case.expected_valid) {
                        if ($validation.IsValid) { $casePassed = $true }
                        else { $errorMsg = "Expected valid module accounting, got: $($validation.Errors -join '; ')" }
                    } elseif (-not $validation.IsValid) {
                        if ($case.expected_error -and @($validation.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }).Count -eq 0) {
                            $errorMsg = "Expected error matching '$($case.expected_error)', got: $($validation.Errors -join '; ')"
                        } else { $casePassed = $true }
                    } else { $errorMsg = 'Expected invalid module accounting, but validation succeeded' }
                }
                "inventory.json" {
                    $invEval = Test-InventoryAccounting -Inventory $case.inventory -XmlData $case.xml_file -CanonicalProof $case.proof -Case $case
                    if ($case.expected_valid) {
                        if ($invEval.IsValid) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Expected valid, got errors: $($invEval.Reasons -join '; ')"
                        }
                    } else {
                        if (-not $invEval.IsValid) {
                            if ($case.expected_error) {
                                $matched = $invEval.Reasons | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) {
                                    $casePassed = $true
                                } else {
                                    $errorMsg = "Expected error matching '$($case.expected_error)', got: $($invEval.Reasons -join '; ')"
                                }
                            } else {
                                $casePassed = $true
                            }
                        } else {
                            $errorMsg = "Expected invalid inventory, but validation succeeded"
                        }
                    }
                }
                "policy.json" {
                    $policyToCheck = $case.policy
                    if ($case.mutations) {
                        $policyToCheck = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                        foreach ($mutation in $case.mutations.PSObject.Properties) {
                            $segments = ([string]$mutation.Name).Split('.')
                            $target = $policyToCheck
                            if ($segments.Length -gt 1) { foreach ($segment in $segments[0..($segments.Length - 2)]) { $target = $target.$segment } }
                            $leaf = $segments[-1]
                            if ($mutation.Value -ceq '__REMOVE__') {
                                $target.PSObject.Properties.Remove($leaf)
                            } else {
                                $target | Add-Member -NotePropertyName $leaf -NotePropertyValue $mutation.Value -Force
                            }
                        }
                    }
                    $polEval = Test-PolicyConfiguration -Policy $policyToCheck -Arguments $case.arguments
                    if ($case.expected_valid) {
                        if ($polEval.IsValid) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Expected valid, got errors: $($polEval.Reasons -join '; ')"
                        }
                    } else {
                        if (-not $polEval.IsValid) {
                            if ($case.expected_error) {
                                $matched = $polEval.Reasons | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) {
                                    $casePassed = $true
                                } else {
                                    $errorMsg = "Expected error matching '$($case.expected_error)', got: $($polEval.Reasons -join '; ')"
                                }
                            } else {
                                $casePassed = $true
                            }
                        } else {
                            $errorMsg = "Expected invalid policy, but validation succeeded"
                        }
                    }
                }
                "policy-entry.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-policy-entry-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -Case ([string]$case.runner_case) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Canonical policy entry-point case failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "freshness.json" {
                    $freshEval = Test-CapturePreflight -Preflight $case.preflight
                    if ($case.expected_valid) {
                        if ($freshEval.IsValid) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Expected valid preflight, got errors: $($freshEval.Errors -join '; ')"
                        }
                    } else {
                        if (-not $freshEval.IsValid) {
                            if ($case.expected_error) {
                                $matched = $freshEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) {
                                    $casePassed = $true
                                } else {
                                    $errorMsg = "Expected error matching '$($case.expected_error)', got: $($freshEval.Errors -join '; ')"
                                }
                            } else {
                                $casePassed = $true
                            }
                        } else {
                            $errorMsg = "Expected invalid preflight, but validation succeeded"
                        }
                    }
                }
                "suites.json" {
                    $suiteEval = Test-SuiteOutcome -SuiteResult $case.suite_result
                    $statusOk = ($suiteEval.Status -eq $case.expected_status)
                    $execOk = ($suiteEval.Executed -eq $case.expected_executed)
                    if ($statusOk -and $execOk) {
                        if ($case.expected_error) {
                            $matched = $suiteEval.Reasons | Where-Object { $_ -like "*$($case.expected_error)*" }
                            if ($matched) {
                                $casePassed = $true
                            } else {
                                $errorMsg = "Expected error matching '$($case.expected_error)', got: $($suiteEval.Reasons -join '; ')"
                            }
                        } else {
                            $casePassed = $true
                        }
                    } else {
                        $errorMsg = "Expected status=$($case.expected_status), executed=$($case.expected_executed); got status=$($suiteEval.Status), executed=$($suiteEval.Executed)"
                    }
                }
                "collection.json" {
                    $collEval = Test-CollectionState -Run $case.collection_run
                    $statusOk = ($collEval.CollectionStatus -eq $case.expected_collection_status)
                    $eligOk = ($collEval.BaselineEligible -eq $case.expected_baseline_eligible)
                    if ($statusOk -and $eligOk) {
                        if ($case.expected_error) {
                            $matched = $collEval.Reasons | Where-Object { $_ -like "*$($case.expected_error)*" }
                            if ($matched) {
                                $casePassed = $true
                            } else {
                                $errorMsg = "Expected error matching '$($case.expected_error)', got: $($collEval.Reasons -join '; ')"
                            }
                        } else {
                            $casePassed = $true
                        }
                    } else {
                        $errorMsg = "Expected status=$($case.expected_collection_status), eligible=$($case.expected_baseline_eligible); got status=$($collEval.CollectionStatus), eligible=$($collEval.BaselineEligible)"
                    }
                }
                "integration.json" {
                    $intEval = Test-IntegrationInvocation -Invocation $case.invocation
                    if ($case.PSObject.Properties['expected_valid']) {
                        if ($case.expected_valid) {
                            if ($intEval.IsValid) { $casePassed = $true }
                            else { $errorMsg = "Expected valid, got errors: $($intEval.Errors -join '; ')" }
                        } else {
                            if (-not $intEval.IsValid) {
                                if ($case.expected_error) {
                                    $matched = $intEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                    if ($matched) { $casePassed = $true }
                                    else { $errorMsg = "Expected error matching '$($case.expected_error)', got: $($intEval.Errors -join '; ')" }
                                } else { $casePassed = $true }
                            } else { $errorMsg = "Expected invalid invocation, but validation succeeded" }
                        }
                    } elseif ($case.PSObject.Properties['expected_integration_status']) {
                        if ($intEval.IntegrationStatus -eq $case.expected_integration_status) { $casePassed = $true }
                        else { $errorMsg = "Expected integration status $($case.expected_integration_status), got $($intEval.IntegrationStatus)" }
                    }
                }
                "capture-result.json" {
                    try {
                        $captureResult = ConvertFrom-CaptureResultOutput -OutputLines $case.output_lines
                        if ($case.expected_valid) {
                            if ($captureResult.run_id -eq $case.expected_run_id -and
                                $captureResult.run_dir -eq $case.expected_run_dir) {
                                $casePassed = $true
                            } else {
                                $errorMsg = "Capture result identity mismatch: run_id=$($captureResult.run_id), run_dir=$($captureResult.run_dir)"
                            }
                        } else {
                            $errorMsg = "Expected capture result parsing to fail, but it succeeded"
                        }
                    } catch {
                        if (-not $case.expected_valid -and $_.Exception.Message.Contains([string]$case.expected_error)) {
                            $casePassed = $true
                        } else {
                            $errorMsg = $_.Exception.Message
                        }
                    }
                }
                "manifest-identity.json" {
                    $identity = Test-CandidateManifestIdentity -Manifest $case.manifest -ExpectedSourceCommit $case.expected_source_commit -ExpectedTargetCommit $case.expected_target_commit
                    if ($identity.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($identity.Errors -join '; ').Contains([string]$case.expected_error)) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Expected identity error '$($case.expected_error)', got: $($identity.Errors -join '; ')"
                        }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($identity.IsValid). Errors: $($identity.Errors -join '; ')"
                    }
                }
                "comparison.json" {
                    $compEval = if ($case.PSObject.Properties['required_module_paths']) {
                        Test-ComparisonModuleAccounting -Modules $case.module_records -RequiredModulePaths @($case.required_module_paths) -Label 'Baseline'
                    } else {
                        Test-ComparisonCase -Case $case
                    }
                    if ($case.PSObject.Properties['expected_passed']) {
                        $observedPassed = if ($case.PSObject.Properties['required_module_paths']) { $compEval.IsValid } else { $compEval.Passed }
                        if ($observedPassed -eq $case.expected_passed) {
                            if ($case.expected_error) {
                                $matched = $compEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) { $casePassed = $true }
                                else { $errorMsg = "Expected an error matching '$($case.expected_error)', got: $($compEval.Errors -join '; ')" }
                            } else { $casePassed = $true }
                        } else { $errorMsg = "Expected passed=$($case.expected_passed), got $observedPassed. Errors: $($compEval.Errors -join '; ')" }
                    } elseif ($case.PSObject.Properties['expected_baseline_valid']) {
                        if ($compEval.BaselineValid -eq $case.expected_baseline_valid) { $casePassed = $true }
                        else { $errorMsg = "Expected baseline valid=$($case.expected_baseline_valid), got $($compEval.BaselineValid)" }
                    } elseif ($case.PSObject.Properties['expected_compatible']) {
                        if ($compEval.Compatible -eq $case.expected_compatible) { $casePassed = $true }
                        else { $errorMsg = "Expected compatible=$($case.expected_compatible), got $($compEval.Compatible)" }
                    }
                }
                "manual-review.json" {
                    if ($case.id -in @('MANUAL_REVIEW_TEMP_CLEANUP_READONLY','MANUAL_REVIEW_TEMP_CLEANUP_UNSAFE_PATH_REJECTED')) {
                        $tempReview = Join-Path ([System.IO.Path]::GetTempPath()) ('chimali-manual-review-' + [guid]::NewGuid().ToString('N') + '.git')
                        $nested = Join-Path $tempReview 'objects'
                        New-Item -ItemType Directory -Path $nested -Force | Out-Null
                        $readOnlyFile = Join-Path $nested 'commit-graph-chain'
                        [System.IO.File]::WriteAllText($readOnlyFile, 'fixture')
                        [System.IO.File]::SetAttributes($readOnlyFile, [System.IO.FileAttributes]::ReadOnly)
                        try {
                            if ($case.id -eq 'MANUAL_REVIEW_TEMP_CLEANUP_UNSAFE_PATH_REJECTED') {
                                $rejected = $false
                                try { Remove-CoverageReviewTemporaryDirectory -Path $nested } catch { $rejected = $true }
                                if (-not $rejected -or -not (Test-Path -LiteralPath $readOnlyFile)) { throw 'Unsafe cleanup path was not rejected before deletion.' }
                            }
                            Remove-CoverageReviewTemporaryDirectory -Path $tempReview
                            if (Test-Path -LiteralPath $tempReview) { throw 'Read-only Git fixture was not removed.' }
                            $casePassed = $true
                        } finally {
                            if (Test-Path -LiteralPath $tempReview) { Remove-CoverageReviewTemporaryDirectory -Path $tempReview }
                        }
                        break
                    }
                    if ($case.tree) {
                        $reviewEval = Test-ManualReviewTreeCase -Case $case
                    } else {
                        $reviewEval = Test-ManualReviewEvidenceCase -Case $case
                    }
                    if ($reviewEval.IsValid -eq [bool]$case.expected_valid) {
                        if ($case.expected_error) {
                            if (@($reviewEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }).Count -eq 0) {
                                $errorMsg = "Expected rejection reason '$($case.expected_error)' was not returned"
                            } else { $casePassed = $true }
                        } elseif ($null -ne $case.PSObject.Properties['expected_new_assessment'] -and
                            [bool]$reviewEval.RequiresNewAssessment -ne [bool]$case.expected_new_assessment) {
                            $errorMsg = "Changed-tree re-assessment requirement mismatch; expected=$($case.expected_new_assessment), actual=$($reviewEval.RequiresNewAssessment)"
                        } else { $casePassed = $true }
                    } else {
                        $errorMsg = "Manual review evidence validity mismatch; expected=$($case.expected_valid), errors=$($reviewEval.Errors -join '; ')"
                    }
                }
                "publication.json" {
                    $pubEval = Test-PublicationCase -Case $case
                    if ($case.expected_valid) {
                        if ($pubEval.IsValid) { $casePassed = $true }
                        else { $errorMsg = "Expected valid publication, got errors: $($pubEval.Errors -join '; ')" }
                    } else {
                        if (-not $pubEval.IsValid) {
                            if ($case.expected_error) {
                                $matched = $pubEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) { $casePassed = $true }
                                else { $errorMsg = "Expected error matching '$($case.expected_error)', got: $($pubEval.Errors -join '; ')" }
                            } else { $casePassed = $true }
                        } else { $errorMsg = "Expected invalid publication, but validation succeeded" }
                    }
                }
                "execution-files.json" {
                    $executionMap = Test-ExecutionFileAttribution -ExecutionFiles $case.execution_files -Artifacts $case.artifacts
                    if ($executionMap.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($executionMap.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected execution-file error '$($case.expected_error)', got: $($executionMap.Errors -join '; ')" }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($executionMap.IsValid). Errors: $($executionMap.Errors -join '; ')"
                    }
                }
                "execution-compatibility.json" {
                    $compatibility = Test-ExecutionCompatibilityEvidence -InventoryModule $case.inventory_module -CounterModule $case.counter_module `
                        -AnalyzerIdentity 'jacoco-0.8.15' -Label ([string]$case.inventory_module.module_path)
                    if ($compatibility.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($compatibility.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected compatibility error '$($case.expected_error)', got: $($compatibility.Errors -join '; ')" }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($compatibility.IsValid). Errors: $($compatibility.Errors -join '; ')"
                    }
                }
                "execution-attribution.json" {
                    $attribution = Test-ExecutionCompatibilityAttribution -CompatibilityReceipt $case.compatibility_receipt `
                        -ManifestExecutionFiles $case.manifest_execution_files -Scope ([string]$case.scope) `
                        -ExpectedVariant ([string]$case.expected_variant) -Workload $case.workload `
                        -ExpectedRunId ([string]$case.expected_run_id) -ExpectedDeviceSerial ([string]$case.expected_device_serial) -Label ([string]$case.scope)
                    if ($attribution.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($attribution.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected attribution error '$($case.expected_error)', got: $($attribution.Errors -join '; ')" }
                    } else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($attribution.IsValid). Errors: $($attribution.Errors -join '; ')" }
                }
                "repository-execution-attribution.json" {
                    $attribution = Test-RepositoryExecutionAttribution -RepositoryExecutionFiles $case.repository_execution_files `
                        -ManifestExecutionFiles $case.manifest_execution_files
                    if ($attribution.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($attribution.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected repository attribution error '$($case.expected_error)', got: $($attribution.Errors -join '; ')" }
                    } else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($attribution.IsValid). Errors: $($attribution.Errors -join '; ')" }
                }
                "junit-outcome.json" {
                    $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-junit-outcome-' + [guid]::NewGuid().ToString('N'))
                    New-Item -ItemType Directory -Path $tempRoot -Force | Out-Null
                    try {
                        $reportPath = Join-Path $tempRoot 'report.xml'
                        [IO.File]::WriteAllText($reportPath, [string]$case.xml, [Text.UTF8Encoding]::new($false))
                        $result = Get-StrictJUnitOutcome -Path $reportPath -ReportIdentity ([string]$case.report_identity)
                        if ($case.related_xml) {
                            $relatedPath = Join-Path $tempRoot 'related.xml'
                            [IO.File]::WriteAllText($relatedPath, [string]$case.related_xml, [Text.UTF8Encoding]::new($false))
                            $related = Get-StrictJUnitOutcome -Path $relatedPath -ReportIdentity ([string]$case.related_identity)
                            if (-not $result.IsValid -or -not $related.IsValid -or
                                [string]$result.Suites[0].suite_name -cne [string]$related.Suites[0].suite_name -or
                                [string]$result.Suites[0].suite_identity -ceq [string]$related.Suites[0].suite_identity) {
                                $errorMsg = 'Repeated suite names across task/device reports were merged or parsed incorrectly'
                            } else { $casePassed = $true }
                        } elseif ($result.IsValid -eq $case.expected_valid) {
                            if (-not $case.expected_error -or ($result.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                            else { $errorMsg = "Expected JUnit error '$($case.expected_error)', got: $($result.Errors -join '; ')" }
                        } else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($result.IsValid). Errors: $($result.Errors -join '; ')" }
                    } finally {
                        Remove-Item -LiteralPath $tempRoot -Recurse -Force
                    }
                }
                "comparison-module-reports.json" {
                    $reportBinding = Test-ComparisonModuleReportArtifact -ModulePath ([string]$case.module_path) `
                        -ExpectedDigest ([string]$case.report_digest) -Artifacts $case.artifacts -Label 'Fixture baseline'
                    if ($reportBinding.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($reportBinding.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected module report artifact error '$($case.expected_error)', got: $($reportBinding.Errors -join '; ')" }
                    } else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($reportBinding.IsValid). Errors: $($reportBinding.Errors -join '; ')" }
                }
                "probe-compatibility.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-probe-mismatch-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "JaCoCo runtime probe compatibility fixture failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "selection.json" {
                    $selectionPolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $receiptRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-selection-fixture-' + [guid]::NewGuid().ToString('N'))
                    try {
                        if ($case.batch_state.receipts) {
                            New-Item -ItemType Directory -Path $receiptRoot -Force | Out-Null
                            foreach ($entry in @(
                                @{ Name = 'focused_result'; Type = 'focused-pass'; Status = 'Passed' },
                                @{ Name = 'repair_result'; Type = 'repair'; Status = 'Completed' },
                                @{ Name = 'reranking'; Type = 'reranking'; Status = 'Complete' }
                            )) {
                                $receipt = $case.batch_state.receipts.($entry.Name)
                                if (-not $receipt -or -not $receipt.artifact_path) { continue }
                                $relative = ([string]$receipt.artifact_path).Replace('\', '/')
                                if ([System.IO.Path]::IsPathRooted($relative) -or $relative -match '(^|/)\.\.(/|$)') { throw 'Selection fixture receipt path must be a safe relative path' }
                                $artifactPath = Join-Path $receiptRoot $relative.Replace('/', [System.IO.Path]::DirectorySeparatorChar)
                                New-Item -ItemType Directory -Path (Split-Path -Parent $artifactPath) -Force | Out-Null
                                $receiptStatus = if ($receipt.status) { [string]$receipt.status } else { $entry.Status }
                                $artifact = [PSCustomObject]@{ receipt_type = $entry.Type; status = $receiptStatus; candidate_id = [string]$case.batch_state.selected_case }
                                $artifact | ConvertTo-Json -Compress | Set-Content -LiteralPath $artifactPath -Encoding utf8
                                $receipt.artifact_path = $artifactPath
                                $receipt.sha256 = Get-FileSha256 -Path $artifactPath
                            }
                            $measurement = $case.batch_state.receipts.measurement
                            if ($measurement) {
                                $bundlePath = Join-Path $receiptRoot 'measurement/bundle'
                                New-Item -ItemType Directory -Path $bundlePath -Force | Out-Null
                                $manifest = [PSCustomObject]@{
                                    run_id = [string]$measurement.run_id
                                    purpose = 'Initial'
                                    git = [PSCustomObject]@{ source_commit = [string]$measurement.candidate_sha; clean_preflight = [bool]$measurement.clean; clean_postflight = [bool]$measurement.clean }
                                    harness = [PSCustomObject]@{ clean = [bool]$measurement.clean }
                                    decisions = [PSCustomObject]@{ collection = 'Complete'; tests = 'Passed' }
                                    suites = @([PSCustomObject]@{ suite_name = 'selection-fixture'; required = $true; tests = 1; skipped = 0; failures = 0; errors = 0 })
                                }
                                switch ([string]$case.measurement_manifest_mutation) {
                                    'wrong-source' { $manifest.git.source_commit = '0000000000000000000000000000000000000000' }
                                    'dirty-postflight' { $manifest.git.clean_postflight = $false }
                                    'missing-required-suite' { $manifest.suites = @() }
                                    'failed-tests' { $manifest.decisions.tests = 'Failed' }
                                }
                                $manifest | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $bundlePath 'manifest.json') -Encoding utf8
                                foreach ($field in @(
                                    @{ Name = 'bundle_path'; Value = $bundlePath },
                                    @{ Name = 'manifest_path'; Value = (Join-Path $bundlePath 'manifest.json') },
                                    @{ Name = 'bundle_digest'; Value = (Get-CoverageBundleDigest -BundlePath $bundlePath) }
                                )) {
                                    if ($measurement.PSObject.Properties[$field.Name]) { $measurement.($field.Name) = $field.Value }
                                    else { $measurement | Add-Member -NotePropertyName $field.Name -NotePropertyValue $field.Value }
                                }
                            }
                            if ($case.tamper_receipt_sha256 -and $case.batch_state.receipts.focused_result) { $case.batch_state.receipts.focused_result.sha256 = ('0' * 64) }
                            if ($case.tamper_measurement_digest -and $measurement) { $measurement.bundle_digest = ('0' * 64) }
                        }
                        $selEval = Test-SelectionCase -Case $case -Policy $selectionPolicy
                    } finally {
                        if (Test-Path -LiteralPath $receiptRoot) { Remove-Item -LiteralPath $receiptRoot -Recurse -Force }
                    }
                    if ($case.expected_error) {
                        $matched = $selEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                        if ($matched) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Expected error matching '$($case.expected_error)', got: $($selEval.Errors -join '; ')"
                        }
                    } else {
                        if ($selEval.IsValid) {
                            $casePassed = $true
                        } else {
                            $errorMsg = "Selection case mismatch: $($selEval.Errors -join '; ')"
                        }
                    }
                }
                "path-containment.json" {
                    if ($case.production_entry_fixture) {
                        $fixtureScript = Join-Path $FixturesDir 'run-path-containment-fixture.ps1'
                        $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                        if ($LASTEXITCODE -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Production path-containment entry fixture failed with exit $LASTEXITCODE`: $($fixtureOutput -join ' ')" }
                    } else {
                        $tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-path-containment-' + [guid]::NewGuid().ToString('N'))
                        try {
                            New-Item -ItemType Directory -Path $tempRoot -Force | Out-Null
                            $parent = Split-Path -Parent $tempRoot
                            $bundlePath = Join-Path $parent 'SealedBundle'
                            $candidatePath = switch ([string]$case.path_case) {
                                'case-insensitive-descendant' { Join-Path $parent 'sealedbundle/ASSESSMENTS' }
                                'exact-parent' { Join-Path $parent 'sealedbundle' }
                                'sibling-directory' { Join-Path $parent 'SealedBundle-assessments' }
                                'normalized-traversal' { Join-Path $parent 'outside/../SealedBundle/assessments' }
                                default { throw "Unknown path containment case: $($case.path_case)" }
                            }
                            $isWithin = Test-CoveragePathWithinRoot -Path $candidatePath -Root $bundlePath
                            if ($isWithin -eq [bool]$case.expected_within) { $casePassed = $true }
                            else { $errorMsg = "Expected containment=$($case.expected_within), got $isWithin for '$candidatePath' under '$bundlePath'" }
                        } finally {
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempRoot)
                            $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-path-containment-*') { throw "Refusing unsafe path fixture cleanup target: $canonicalTemp" }
                            if (Test-Path -LiteralPath $canonicalTemp) { [System.IO.Directory]::Delete($canonicalTemp, $true) }
                        }
                    }
                }
                "baselines.json" {
                    $baseEval = Test-BaselineCase -Case $case
                    if ($baseEval.Reusable -eq $case.expected_reusable) {
                        if ($case.expected_error) {
                            $matched = $baseEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                            if ($matched) { $casePassed = $true }
                            else { $errorMsg = "Expected error matching '$($case.expected_error)', got: $($baseEval.Errors -join '; ')" }
                        } else {
                            $casePassed = $true
                        }
                    } else {
                        $errorMsg = "Expected reusable=$($case.expected_reusable), got $($baseEval.Reusable)"
                    }
                }
                "trusted-comparison.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $candidateManifest = $case.candidate | ConvertTo-Json -Depth 60 | ConvertFrom-Json
                    $baselineManifest = $case.baseline | ConvertTo-Json -Depth 60 | ConvertFrom-Json
                    $acceptedBaselineIndex = $case.accepted_baseline_index
                    $removedModulePaths = @($case.removed_module_paths | Where-Object { -not [string]::IsNullOrWhiteSpace([string]$_) })
                    if (-not $case.candidate -or -not $case.baseline) {
                        $validTemplate = @($content.cases | Where-Object { $_.id -eq 'TRUSTED_COMP_001_VALID_BASELINE' })[0]
                        $candidateManifest = $validTemplate.candidate | ConvertTo-Json -Depth 60 | ConvertFrom-Json
                        $baselineManifest = $validTemplate.baseline | ConvertTo-Json -Depth 60 | ConvertFrom-Json
                    }
                    if ($case.transformed_target) {
                        $validTemplate = @($content.cases | Where-Object { $_.id -eq 'TRUSTED_COMP_001_VALID_BASELINE' })[0]
                        $candidateManifest = $validTemplate.candidate | ConvertTo-Json -Depth 60 | ConvertFrom-Json
                        $baselineManifest = $validTemplate.baseline | ConvertTo-Json -Depth 60 | ConvertFrom-Json
                        $target = 'a' * 40; $tested = 'b' * 40; $targetTree = 'c' * 40; $testedTree = 'd' * 40
                        $candidateManifest | Add-Member -Force -NotePropertyName purpose -NotePropertyValue 'Candidate'
                        $candidateManifest.git.target_commit = $target
                        $baselineManifest | Add-Member -Force -NotePropertyName purpose -NotePropertyValue 'Comparison'
                        $baselineManifest | Add-Member -Force -NotePropertyName run_id -NotePropertyValue '00000000-0000-4000-8000-000000000777'
                        $baselineManifest.git.source_commit = $tested
                        $baselineManifest.git | Add-Member -Force -NotePropertyName source_tree -NotePropertyValue $testedTree
                        $baselineManifest.git | Add-Member -Force -NotePropertyName target_commit -NotePropertyValue $target
                        $baselineManifest.git | Add-Member -Force -NotePropertyName original_target_commit -NotePropertyValue $target
                        $baselineManifest.git | Add-Member -Force -NotePropertyName original_target_tree -NotePropertyValue $targetTree
                        $baselineManifest.git | Add-Member -Force -NotePropertyName tested_tree -NotePropertyValue $testedTree
                        $transform = [PSCustomObject]@{
                            schema_version = '1.0'; method = 'SingleAgpVersionCatalogUpgrade'; from_agp = '9.4.1'; to_agp = '9.5.1'
                            procedure = 'One-line version catalog change from AGP 9.4.1 to 9.5.1'; git_version = '2.56.1'; powershell_version = '7.6.9'
                            changed_path = 'gradle/libs.versions.toml'; original_commit = $target; tested_commit = $tested
                            original_tree = $targetTree; tested_tree = $testedTree; original_file_sha256 = ('1' * 64)
                            tested_file_sha256 = ('2' * 64); diff_sha256 = ('3' * 64); record_sha256 = ''
                        }
                        $transform.record_sha256 = Get-TargetTransformRecordDigest -Record $transform
                        $baselineManifest.git | Add-Member -Force -NotePropertyName target_transform -NotePropertyValue $transform
                        $baselineManifest.toolchain.android_gradle_plugin = '9.5.1'
                        $candidateManifest.toolchain.android_gradle_plugin = '9.5.1'
                        $candidateRuntime = New-FixtureRuntimeIdentity -Policy $coveragePolicy
                        $baselineRuntime = $candidateRuntime | ConvertTo-Json -Depth 40 | ConvertFrom-Json
                        $candidateRuntimeCopy = $candidateRuntime | ConvertTo-Json -Depth 40 | ConvertFrom-Json
                        foreach ($runtimeCollection in @('java_compilers', 'kotlin_compilers', 'host_test_jvms')) {
                            $candidateRuntimeCopy.$runtimeCollection = @($candidateRuntimeCopy.$runtimeCollection | Where-Object { $_.task_path -notlike ':core:bluetooth:*' })
                        }
                        $baselineManifest.toolchain | Add-Member -Force -NotePropertyName runtime -NotePropertyValue $baselineRuntime
                        $candidateManifest.toolchain | Add-Member -Force -NotePropertyName runtime -NotePropertyValue $candidateRuntimeCopy
                        $harnessDigests = @{}
                        foreach ($harnessFile in @($coveragePolicy.harness_requirements.required_files)) { $harnessDigests[$harnessFile] = 'f' * 64 }
                        $candidateManifest.harness = [PSCustomObject]@{ file_sha256 = [PSCustomObject]$harnessDigests }
                        $baselineManifest.harness = [PSCustomObject]@{ file_sha256 = [PSCustomObject]$harnessDigests }
                        if ($case.mutation -eq 'target-tree') { $targetTree = 'e' * 40 }
                        $acceptedBaselineIndex = [PSCustomObject]@{
                            provenance = 'TransformedTargetComparison'; run_id = [string]$baselineManifest.run_id
                            target_commit = $target; target_tree = if ($case.mutation -eq 'target-tree') { 'e' * 40 } else { $targetTree }
                            tested_commit = $tested; tested_tree = $testedTree
                            transform_record_digest = if ($case.mutation -eq 'transform-digest') { '4' * 64 } else { $transform.record_sha256 }
                            refresh_method = 'OwnerReviewedAgp951TransformedTargetRefresh'
                        }
                        $candidateManifest.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $candidateManifest.toolchain -Device $candidateManifest.device -HarnessFileDigests $candidateManifest.harness.file_sha256
                        $baselineManifest.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $baselineManifest.toolchain -Device $baselineManifest.device -HarnessFileDigests $baselineManifest.harness.file_sha256
                    } elseif ($case.expected_valid) {
                        $fixtureRuntime = New-FixtureRuntimeIdentity -Policy $coveragePolicy
                        $candidateManifest.toolchain | Add-Member -NotePropertyName runtime -NotePropertyValue $fixtureRuntime -Force
                        $baselineManifest.toolchain | Add-Member -NotePropertyName runtime -NotePropertyValue $fixtureRuntime -Force
                        $harnessDigests = @{}
                        foreach ($harnessFile in @($coveragePolicy.harness_requirements.required_files)) { $harnessDigests[$harnessFile] = 'f' * 64 }
                        $candidateManifest.harness.file_sha256 = [PSCustomObject]$harnessDigests
                        $baselineManifest.harness.file_sha256 = [PSCustomObject]$harnessDigests
                        $candidateManifest.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $candidateManifest.toolchain -Device $candidateManifest.device -HarnessFileDigests $candidateManifest.harness.file_sha256
                        $baselineManifest.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $baselineManifest.toolchain -Device $baselineManifest.device -HarnessFileDigests $baselineManifest.harness.file_sha256
                    }
                    if ($case.mutation -eq 'unproven-removal') { $removedModulePaths = @() }
                    $comparison = Test-TrustedComparisonManifest -CandidateManifest $candidateManifest -BaselineManifest $baselineManifest `
                        -AcceptedBaselineIndex $acceptedBaselineIndex -Policy $coveragePolicy `
                        -ComparisonOnlyTransformedTarget:([bool]$case.comparison_only) -RemovedModulePaths $removedModulePaths
                    if ($comparison.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($comparison.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected error '$($case.expected_error)', got: $($comparison.Errors -join '; ')" }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($comparison.IsValid). Errors: $($comparison.Errors -join '; ')"
                    }
                }
                "promoted-comparison-binding.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $templatePath = Join-Path $FixturesDir 'trusted-comparison.json'
                    $template = Read-SafeJson -Path $templatePath
                    $validTemplate = @($template.cases | Where-Object { $_.id -eq 'TRUSTED_COMP_001_VALID_BASELINE' })[0]
                    $candidate = $validTemplate.candidate | ConvertTo-Json -Depth 40 | ConvertFrom-Json
                    $baseline = $validTemplate.baseline | ConvertTo-Json -Depth 40 | ConvertFrom-Json
                    $candidateTarget = 'c' * 40
                    $testedCommit = 'b' * 40
                    $testedTree = 'd' * 40
                    $runId = '00000000-0000-4000-8000-000000000761'
                    $candidate.git.target_commit = $candidateTarget
                    $baseline.git.source_commit = $testedCommit
                    $baseline.git | Add-Member -NotePropertyName source_tree -NotePropertyValue $testedTree -Force
                    $baseline | Add-Member -NotePropertyName run_id -NotePropertyValue $runId -Force
                    $fixtureRuntime = New-FixtureRuntimeIdentity -Policy $coveragePolicy
                    $candidate.toolchain | Add-Member -NotePropertyName runtime -NotePropertyValue $fixtureRuntime -Force
                    $baseline.toolchain | Add-Member -NotePropertyName runtime -NotePropertyValue $fixtureRuntime -Force
                    $harnessDigests = @{}
                    foreach ($harnessFile in @($coveragePolicy.harness_requirements.required_files)) { $harnessDigests[$harnessFile] = 'f' * 64 }
                    $candidate.harness.file_sha256 = [PSCustomObject]$harnessDigests
                    $baseline.harness.file_sha256 = [PSCustomObject]$harnessDigests
                    $index = [PSCustomObject]@{
                        provenance = 'ArchivedAcceptedRun';
                        target_commit = $candidateTarget;
                        tested_commit = if ($case.mutation -eq 'commit') { 'e' * 40 } else { $testedCommit };
                        integrated_commit = $candidateTarget;
                        tested_tree = $testedTree;
                        target_tree = if ($case.mutation -eq 'tree') { 'f' * 40 } else { $testedTree };
                        run_id = if ($case.mutation -eq 'run') { '00000000-0000-4000-8000-000000000762' } else { $runId }
                    }
                    $candidate.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $candidate.toolchain -Device $candidate.device -HarnessFileDigests $candidate.harness.file_sha256
                    $baseline.measurement_fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $baseline.toolchain -Device $baseline.device -HarnessFileDigests $baseline.harness.file_sha256
                    $comparison = Test-TrustedComparisonManifest -CandidateManifest $candidate -BaselineManifest $baseline -AcceptedBaselineIndex $index -Policy $coveragePolicy
                    if ($comparison.IsValid -eq $case.expected_valid) { $casePassed = $true }
                    else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($comparison.IsValid). Errors: $($comparison.Errors -join '; ')" }
                }
                "comparison-bundle-junit.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $tempBundle = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-baseline-junit-' + [guid]::NewGuid().ToString('N'))
                    $testReportDir = Join-Path $tempBundle 'reports/tests'
                    New-Item -ItemType Directory -Path $testReportDir -Force | Out-Null
                    try {
                        $reportRelativePath = if ($case.missing_report) { 'reports/tests/TEST-missing.xml' } else { 'reports/tests/TEST-fixture.xml' }
                        $reportPath = Join-Path $tempBundle $reportRelativePath
                        $reportDigest = ('0' * 64)
                        if (-not $case.missing_report) {
                            [System.IO.File]::WriteAllText($reportPath, [string]$case.xml, [System.Text.UTF8Encoding]::new($false))
                            $reportDigest = Get-FileSha256 -Path $reportPath
                        }
                        $syntheticManifest = [PSCustomObject]@{
                            artifacts = @([PSCustomObject]@{ path = $reportRelativePath; sha256 = $reportDigest })
                            suites = @($case.suite)
                        }
                        $bundleCheck = Test-ComparisonBundleEvidence -BundlePath $tempBundle -Manifest $syntheticManifest -Policy $coveragePolicy
                        $matched = @($bundleCheck.Errors | Where-Object { $_ -like "*$($case.expected_error)*" })
                        if ($matched.Count -gt 0) { $casePassed = $true }
                        else { $errorMsg = "Expected baseline bundle rejection '$($case.expected_error)', got: $($bundleCheck.Errors -join '; ')" }
                    } finally {
                        $canonicalTemp = [System.IO.Path]::GetFullPath($tempBundle)
                        $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                        if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-baseline-junit-*') {
                            throw "Refusing to remove unexpected comparison fixture path: $canonicalTemp"
                        }
                        [System.IO.Directory]::Delete($canonicalTemp, $true)
                    }
                }
                "comparison-repository.json" {
                    $tempBundle = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-repository-evidence-' + [guid]::NewGuid().ToString('N'))
                    $reportDir = Join-Path $tempBundle 'reports'
                    New-Item -ItemType Directory -Path $reportDir -Force | Out-Null
                    try {
                        $reportPath = Join-Path $reportDir 'repository.xml'
                        $xmlCovered = if ($case.xml_instruction_covered -ne $null) { [string]$case.xml_instruction_covered } else { '8' }
                        $xmlMissed = if ($case.xml_instruction_missed -ne $null) { [string]$case.xml_instruction_missed } else { '2' }
                        $xmlBranchCovered = if ($case.xml_branch_covered -ne $null) { [string]$case.xml_branch_covered } else { '3' }
                        $xml = "<report name=`"fixture`"><counter type=`"INSTRUCTION`" missed=`"$xmlMissed`" covered=`"$xmlCovered`"/><counter type=`"BRANCH`" missed=`"1`" covered=`"$xmlBranchCovered`"/></report>"
                        if (-not $case.missing_report) { [System.IO.File]::WriteAllText($reportPath, $xml, [System.Text.UTF8Encoding]::new($false)) }
                        $reportDigest = if (Test-Path -LiteralPath $reportPath) { Get-FileSha256 -Path $reportPath } else { '0' * 64 }
                        $counterCovered = if ($case.counter_instruction_covered -ne $null) { [string]$case.counter_instruction_covered } else { '8' }
                        $counterMissed = if ($case.counter_instruction_missed -ne $null) { [string]$case.counter_instruction_missed } else { '2' }
                        $counterTotal = if ($case.counter_instruction_total -ne $null) { [string]$case.counter_instruction_total } else { '10' }
                        if ($case.bad_counter_report_digest) { $reportDigest = 'a' * 64 }
                        $artifactDigest = if (Test-Path -LiteralPath $reportPath) { Get-FileSha256 -Path $reportPath } else { '0' * 64 }
                        $artifacts = if ($case.missing_artifact) { @() } else { @([PSCustomObject]@{ path = 'reports/repository.xml'; sha256 = $artifactDigest }) }
                        $manifest = [PSCustomObject]@{ artifacts = $artifacts }
                        $counters = [PSCustomObject]@{ repository = [PSCustomObject]@{
                            report_digest = $reportDigest
                            instruction = [PSCustomObject]@{
                                covered = [System.Numerics.BigInteger]::Parse($counterCovered, [Globalization.CultureInfo]::InvariantCulture)
                                missed = [System.Numerics.BigInteger]::Parse($counterMissed, [Globalization.CultureInfo]::InvariantCulture)
                                total = [System.Numerics.BigInteger]::Parse($counterTotal, [Globalization.CultureInfo]::InvariantCulture)
                            }
                            branch = [PSCustomObject]@{ covered = [System.Numerics.BigInteger]3; missed = [System.Numerics.BigInteger]1; total = [System.Numerics.BigInteger]4 }
                        } }
                        if ($case.missing_canonical_repository) { $counters.repository = $null }
                        if ($case.missing_canonical_repository) {
                            $repoXmlDocument = Read-SafeXml -Path $reportPath
                            $binding = Test-CanonicalRepositoryReportBinding -XmlDocument $repoXmlDocument -RepositoryCounters $null `
                                -ReportDigest $reportDigest -ExpectedReportDigest $reportDigest -Label 'Fixture repository'
                            $result = @{ IsValid = $binding.IsValid; Errors = $binding.Errors }
                        } elseif ($case.missing_report -or $case.missing_artifact) {
                            # Exercise the public baseline wrapper for missing artifact/path failures.
                            # The empty inventory is enough to get past its presence guard; the
                            # missing report-input evidence remains an additional fail-closed error.
                            [PSCustomObject]@{ modules=@() } | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $tempBundle 'inventory.json') -Encoding utf8
                            $result = Test-ComparisonRepositoryEvidence -BundlePath $tempBundle -Manifest $manifest -Counters $counters
                        } else {
                            $repoXmlDocument = Read-SafeXml -Path $reportPath
                            $actualReportDigest = Get-FileSha256 -Path $reportPath
                            $binding = Test-CanonicalRepositoryReportBinding -XmlDocument $repoXmlDocument -RepositoryCounters $counters.repository `
                                -ReportDigest $actualReportDigest -ExpectedReportDigest ([string]$counters.repository.report_digest) -Label 'Fixture repository'
                            $result = @{ IsValid = $binding.IsValid; Errors = $binding.Errors }
                        }
                        if ($result.IsValid -eq $case.expected_valid) {
                            if (-not $case.expected_error -or ($result.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                            else { $errorMsg = "Expected repository evidence error '$($case.expected_error)', got: $($result.Errors -join '; ')" }
                        } else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($result.IsValid): $($result.Errors -join '; ')" }
                    } finally {
                        $canonicalTemp = [System.IO.Path]::GetFullPath($tempBundle)
                        $canonicalTempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\', '/')
                        if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $canonicalTempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-repository-evidence-*') { throw "Refusing to remove unexpected comparison fixture path: $canonicalTemp" }
                        [System.IO.Directory]::Delete($canonicalTemp, $true)
                    }
                }
                "comparison-module-binding.json" {
                    $required = @(':core:security', ':core:domain', ':core:data', ':feature:fido2', ':feature:authenticator')
                    $inventoryModules = @($case.inventory_modules | ForEach-Object { [PSCustomObject]@{ module_path = [string]$_ } })
                    $counterModules = @($case.counter_modules | ForEach-Object { [PSCustomObject]@{ module_path = [string]$_ } })
                    $binding = Test-ComparisonModuleSetBinding -InventoryModules $inventoryModules -CounterModules $counterModules -RequiredModulePaths $required -Label 'Baseline'
                    $matched = @($binding.Errors | Where-Object { $_ -like "*$($case.expected_error)*" })
                    if ($binding.IsValid -eq [bool]$case.expected_valid -and (-not $case.expected_error -or $matched.Count -gt 0)) {
                        $casePassed = $true
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid) and error '$($case.expected_error)', got valid=$($binding.IsValid): $($binding.Errors -join '; ')"
                    }
                }
                "comparison-inventory-structure.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $coveragePolicy = $coveragePolicy | ConvertTo-Json -Depth 100 | ConvertFrom-Json
                    $caseModulePaths = @($case.inventory_modules | ForEach-Object { [string]$_.module_path })
                    foreach ($configuredModule in @($coveragePolicy.production_scope.variants.PSObject.Properties.Name)) {
                        if ($configuredModule -notin $caseModulePaths) { $coveragePolicy.production_scope.variants.PSObject.Properties.Remove($configuredModule) }
                    }
                    $inventoryModules = @($case.inventory_modules | ForEach-Object {
                        $modulePath = [string]$_.module_path
                        $variant = [string]$coveragePolicy.production_scope.variants.$modulePath
                        $compilation = $coveragePolicy.production_scope.compilations.$variant
                        [PSCustomObject]@{
                            module_path = $modulePath
                            tier = $_.tier
                            project_directory = [string]$_.project_directory
                            selected_variant = $variant
                            compiler_tasks = @($compilation.compiler_tasks | ForEach-Object { "${modulePath}:$_" })
                            source_roots = @('src/main/kotlin')
                            output_directories = @('build/classes/fixture')
                            excluded_class_patterns = if ($_.PSObject.Properties['excluded_class_patterns']) { @($_.excluded_class_patterns) } else { @() }
                            excluded_class_sources = if ($_.PSObject.Properties['excluded_class_sources']) { @($_.excluded_class_sources) } else { @() }
                        }
                    })
                    $binding = Test-ComparisonInventoryStructure -InventoryModules $inventoryModules -Policy $coveragePolicy -Label 'Baseline'
                    $matched = @($binding.Errors | Where-Object { $_ -like "*$($case.expected_error)*" })
                    if ($binding.IsValid -eq [bool]$case.expected_valid -and (-not $case.expected_error -or $matched.Count -gt 0)) {
                        $casePassed = $true
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid) and error '$($case.expected_error)', got valid=$($binding.IsValid): $($binding.Errors -join '; ')"
                    }
                }
                "accepted-baseline-index.json" {
                    $indexEval = Test-AcceptedBaselineIndex -Index $case.index -ExpectedTargetCommit $case.expected_target -ActualBundleDigest $case.actual_digest
                    if ($indexEval.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($indexEval.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected index error '$($case.expected_error)', got: $($indexEval.Errors -join '; ')" }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($indexEval.IsValid). Errors: $($indexEval.Errors -join '; ')"
                    }
                }
                "target-transformation.json" {
                    $record = [PSCustomObject]@{
                        schema_version = '1.0'; method = 'SingleAgpVersionCatalogUpgrade'; from_agp = '9.4.1'; to_agp = '9.5.1'
                        procedure = 'One-line version catalog change from AGP 9.4.1 to 9.5.1'; git_version = '2.51.0'; powershell_version = '7.5.4'
                        changed_path = 'gradle/libs.versions.toml'; original_commit = 'a' * 40; tested_commit = 'b' * 40
                        original_tree = 'c' * 40; tested_tree = 'd' * 40; original_file_sha256 = '1' * 64; tested_file_sha256 = '2' * 64
                        diff_sha256 = 'e' * 64; record_sha256 = ''
                    }
                    $record.record_sha256 = Get-TargetTransformRecordDigest -Record $record
                    $resolution = @"
Root project 'Chimali'
classpath
+--- com.android.application:com.android.application.gradle.plugin:9.5.1
|    \--- com.android.tools.build:gradle:9.5.1
"@
                    switch ([string]$case.mutation) {
                        'wrong-source-version' { $record.from_agp = '9.3.0' }
                        'changed-path' { $record.changed_path = 'app/build.gradle.kts' }
                        'altered-tested-tree' { $record.tested_tree = 'f' * 40 }
                        'altered-diff-digest' { $record.diff_sha256 = '0' * 64 }
                        'altered-original-file-digest' { $record.original_file_sha256 = '0' * 64 }
                        'altered-record-digest' { $record.record_sha256 = '0' * 64 }
                        'resolved-agp-mismatch' { $resolution = $resolution.Replace('9.5.1', '9.4.1') }
                    }
                    $validation = Test-TargetTransformRecord -Record $record
                    $resolvedVersion = Get-ResolvedAndroidGradlePluginVersion -ReportText $resolution
                    if ($resolvedVersion -cne [string]$record.to_agp) { $validation.IsValid = $false }
                    if ($validation.IsValid -eq $case.expected_valid) { $casePassed = $true }
                    else { $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($validation.IsValid): $($validation.Errors -join '; ')" }
                }
                "initial-baseline.json" {
                    if ($case.id -eq 'INITIAL_BASE_006_PUBLISHER_REJECTS_UNBOUND_INITIAL_RUN') {
                        $fixtureScript = Join-Path $FixturesDir 'run-initial-baseline-rejection-fixture.ps1'
                        $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                        if ($LASTEXITCODE -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Initial-baseline publisher rejection fixture failed: $($fixtureOutput -join ' ')" }
                        break
                    }
                    $sourceCommit = 'a' * 40
                    $manifest = [PSCustomObject]@{
                        run_id = '00000000-0000-4000-8000-000000000061'
                        purpose = 'Initial'
                        policy_id = 'chimali-coverage-v1'
                        git = [PSCustomObject]@{ source_commit = $sourceCommit; source_tree = ('b' * 40); target_commit = $sourceCommit; initial_target_ref = 'lab/or/main' }
                        suites = @([PSCustomObject]@{ suite_name = 'host-required'; required = $true; tests = 1; skipped = 0; failures = 0; errors = 0 })
                    }
                    $decision = [PSCustomObject]@{
                        run_id = $manifest.run_id; manifest_digest = 'c' * 64; overall_passed = $true
                        decisions = [PSCustomObject]@{ collection = 'Complete'; tests = 'Passed'; floors = 'Passed' }
                    }
                    $decisionMain = $sourceCommit
                    switch ($case.id) {
                        'INITIAL_BASE_002_SOURCE_REF_REQUIRED' { $manifest.git.initial_target_ref = 'origin/main' }
                        'INITIAL_BASE_003_MAIN_MUST_EQUAL_MEASURED_SOURCE' { $decisionMain = 'd' * 40 }
                        'INITIAL_BASE_004_REQUIRED_SUITES_MUST_PASS' { $manifest.suites[0].failures = 1 }
                        'INITIAL_BASE_005_REVIEWED_POLICY_REQUIRED' { $manifest.policy_id = 'unreviewed-policy' }
                    }
                    $result = Test-InitialBaselineReadiness -Manifest $manifest -Decision $decision `
                        -ExpectedSourceCommit $sourceCommit -ExpectedMainCommit $decisionMain -ExpectedPolicyId 'chimali-coverage-v1'
                    if ($result.IsValid -eq $case.expected_valid) { $casePassed = $true }
                    else { $errorMsg = "Expected initial baseline readiness=$($case.expected_valid), errors=$($result.Errors -join '; ')" }
                }
                "manual-baseline-promotion.json" {
                    if ($case.id -eq 'MANUAL_PROMO_017_VERIFIER_CREDENTIAL_ISOLATION') {
                        $tempVerifier = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-verifier-fixture-' + [guid]::NewGuid().ToString('N'))
                        $names = @('CHIMALI_COVERAGE_PUBLISH_TOKEN','GH_TOKEN','GIT_CONFIG_COUNT','GIT_CONFIG_KEY_0','GIT_CONFIG_VALUE_0')
                        $saved = @{}
                        foreach ($name in $names) { $saved[$name] = [Environment]::GetEnvironmentVariable($name, 'Process') }
                        New-Item -ItemType Directory -Path $tempVerifier -Force | Out-Null
                        try {
                            $script = Join-Path $tempVerifier 'verify.ps1'
                            $output = Join-Path $tempVerifier 'result.txt'
                            [System.IO.File]::WriteAllText($script, @'
param([string]$OutputPath)
$names = @('CHIMALI_COVERAGE_PUBLISH_TOKEN','GH_TOKEN','GITHUB_TOKEN','GIT_CONFIG_COUNT','GIT_CONFIG_KEY_0','GIT_CONFIG_VALUE_0')
foreach ($name in $names) { if ([Environment]::GetEnvironmentVariable($name, 'Process')) { exit 1 } }
[System.IO.File]::WriteAllText($OutputPath, 'isolated')
exit 0
'@)
                            $env:CHIMALI_COVERAGE_PUBLISH_TOKEN = 'fixture-secret'
                            $env:GH_TOKEN = 'fixture-gh-secret'
                            $env:GIT_CONFIG_COUNT = '1'; $env:GIT_CONFIG_KEY_0 = 'fixture.test'; $env:GIT_CONFIG_VALUE_0 = 'fixture-header'
                            $exitCode = Invoke-CoverageVerifierWithoutPublisherCredential -ScriptPath $script -WorkingDirectory $tempVerifier -Arguments @('-OutputPath', $output)
                            if ($exitCode -ne 0 -or -not (Test-Path -LiteralPath $output) -or
                                $env:CHIMALI_COVERAGE_PUBLISH_TOKEN -cne 'fixture-secret' -or $env:GH_TOKEN -cne 'fixture-gh-secret' -or
                                $env:GIT_CONFIG_COUNT -cne '1' -or $env:GIT_CONFIG_VALUE_0 -cne 'fixture-header') {
                                throw 'Verifier inherited publisher credentials or the parent environment was not restored.'
                            }
                            $casePassed = $true
                        } finally {
                            foreach ($name in $names) { [Environment]::SetEnvironmentVariable($name, $saved[$name], 'Process') }
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempVerifier)
                            $tempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\','/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $tempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-verifier-fixture-*') { throw 'Refusing to remove unexpected verifier fixture path.' }
                            if (Test-Path -LiteralPath $canonicalTemp) { [System.IO.Directory]::Delete($canonicalTemp, $true) }
                        }
                        break
                    }
                    if ($case.id -match '^MANUAL_PROMO_01[3-6]_') {
                        $tempHarness = Join-Path ([System.IO.Path]::GetTempPath()) ('coverage-verifier-fixture-' + [guid]::NewGuid().ToString('N'))
                        New-Item -ItemType Directory -Path $tempHarness -Force | Out-Null
                        try {
                            & git init --quiet $tempHarness
                            if ($LASTEXITCODE -ne 0) { throw 'Cannot initialize verifier fixture.' }
                            & git -C $tempHarness config user.name 'Coverage Fixture'
                            & git -C $tempHarness config user.email 'coverage-fixture@example.invalid'
                            [System.IO.File]::WriteAllText((Join-Path $tempHarness 'fixture.txt'), 'trusted')
                            & git -C $tempHarness add -- fixture.txt
                            $tree = (& git -C $tempHarness write-tree).Trim()
                            $commit = ('fixture verifier' | & git -C $tempHarness -c commit.gpgsign=false commit-tree $tree).Trim()
                            if ($LASTEXITCODE -ne 0) { throw 'Cannot create verifier fixture commit.' }
                            & git -C $tempHarness update-ref HEAD $commit
                            $expected = $commit; $candidate = 'a' * 40
                            switch ($case.id) {
                                'MANUAL_PROMO_014_DIRTY_VERIFIER_REJECTED' { [System.IO.File]::WriteAllText((Join-Path $tempHarness 'fixture.txt'), 'changed') }
                                'MANUAL_PROMO_015_WRONG_VERIFIER_REVISION_REJECTED' { $expected = 'b' * 40 }
                                'MANUAL_PROMO_016_CANDIDATE_AS_VERIFIER_REJECTED' { $candidate = $commit }
                            }
                            $harnessResult = Test-ManualVerificationHarness -Root $tempHarness -ExpectedCommit $expected -CandidateCommit $candidate
                            if ($harnessResult.IsValid -eq [bool]$case.expected_valid) { $casePassed = $true }
                            else { $errorMsg = "Verification harness validation mismatch: $($harnessResult.Errors -join '; ')" }
                        } finally {
                            $canonicalTemp = [System.IO.Path]::GetFullPath($tempHarness)
                            $tempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath()).TrimEnd('\','/')
                            if ([System.IO.Path]::GetDirectoryName($canonicalTemp) -ne $tempRoot -or [System.IO.Path]::GetFileName($canonicalTemp) -notlike 'coverage-verifier-fixture-*') { throw 'Refusing to remove unexpected verifier fixture path.' }
                            if (Test-Path -LiteralPath $canonicalTemp) {
                                Get-ChildItem -LiteralPath $canonicalTemp -Force -Recurse | ForEach-Object { if ($_.Attributes -band [System.IO.FileAttributes]::ReadOnly) { $_.Attributes = $_.Attributes -band (-bnot [System.IO.FileAttributes]::ReadOnly) } }
                                [System.IO.Directory]::Delete($canonicalTemp, $true)
                            }
                        }
                        break
                    }
                    $candidateSha = 'a' * 40; $candidateTree = 'b' * 40; $mergeSha = 'c' * 40
                    $runId = '00000000-0000-4000-8000-000000000062'
                    $indexDigest = 'd' * 64; $bundleDigest = 'e' * 64; $manifestDigest = 'f' * 64
                    $manifest = [PSCustomObject]@{
                        run_id = $runId; policy_id = 'chimali-coverage-v1'; measurement_fingerprint = 'scope-1'
                        git = [PSCustomObject]@{ source_commit = $candidateSha; source_tree = $candidateTree }
                    }
                    $assessmentRecord = [PSCustomObject]@{
                        decision = 'PASS'; run = [PSCustomObject]@{ id = $runId; manifest_digest = $manifestDigest; bundle_digest = $bundleDigest }
                        candidate = [PSCustomObject]@{ commit = $candidateSha; tree = $candidateTree }
                        policy = [PSCustomObject]@{ id = 'chimali-coverage-v1'; scope_fingerprint = 'scope-1' }
                    }
                    $promotion = [PSCustomObject]@{
                        decision = 'PROMOTE'; repository = 'octaviordz/chimali'; run_id = $runId; bundle_digest = $bundleDigest
                        manifest_digest = $manifestDigest; actor = [PSCustomObject]@{ authenticated_user = 'reviewer'; permission = 'write' }
                        reviewed_by = 'reviewer'; reviewed_head = $candidateSha; tested_tree = $candidateTree; github_review_id = '71'
                        base = '9' * 40
                        integrated_commit = $mergeSha; integrated_tree = $candidateTree; expected_old_index_digest = $indexDigest
                        pull_request = [PSCustomObject]@{ number = 17 }
                    }
                    $pull = [PSCustomObject]@{ number = 17; state = 'closed'; merged = $true; merge_commit_sha = $mergeSha; base = [PSCustomObject]@{ ref = 'main'; sha = '9' * 40 } }
                    $githubReview = [PSCustomObject]@{ id = 71; state = 'APPROVED'; user = [PSCustomObject]@{ login = 'reviewer' }; commit_id = $candidateSha }
                    $actualMergeTree = $candidateTree; $actualIndexDigest = $indexDigest; $authenticatedUser = 'reviewer'
                    if ($case.id -match '^MANUAL_PROMO_0(07|08|09|10|11|12)_') {
                        $authenticatedUser = 'octaviordz'
                        $promotion.actor.authenticated_user = 'octaviordz'
                        $promotion.reviewed_by = 'octaviordz'
                        $pull | Add-Member -NotePropertyName user -NotePropertyValue ([PSCustomObject]@{ login = 'octaviordz' })
                        $githubReview.state = 'COMMENTED'
                        $githubReview.user.login = 'octaviordz'
                        $githubReview | Add-Member -NotePropertyName body -NotePropertyValue "Manual coverage review ACCEPT for run $runId; tested tree $candidateTree; prospective tree $candidateTree. Hosted coverage check remains unverified."
                    }
                    switch ($case.id) {
                        'MANUAL_PROMO_002_UNAUTHENTICATED_PROMOTER_REJECTED' { $authenticatedUser = 'intruder' }
                        'MANUAL_PROMO_003_GITHUB_APPROVAL_MISMATCH_REJECTED' { $githubReview.commit_id = '9' * 40 }
                        'MANUAL_PROMO_004_MERGED_TREE_MISMATCH_REJECTED' { $actualMergeTree = '8' * 40 }
                        'MANUAL_PROMO_005_CHANGED_ACCEPTED_INDEX_REJECTED' { $actualIndexDigest = '7' * 64 }
                        'MANUAL_PROMO_006_REVIEWED_BASE_MISMATCH_REJECTED' { $promotion.base = '8' * 40 }
                        'MANUAL_PROMO_008_NON_OWNER_COMMENT_REJECTED' { $authenticatedUser = 'reviewer'; $promotion.actor.authenticated_user = 'reviewer'; $promotion.reviewed_by = 'reviewer'; $githubReview.user.login = 'reviewer' }
                        'MANUAL_PROMO_009_OWNER_COMMENT_BODY_MISMATCH_REJECTED' { $githubReview.body = 'Manual coverage review ACCEPT for another run.' }
                        'MANUAL_PROMO_010_OWNER_COMMENT_HEAD_MISMATCH_REJECTED' { $githubReview.commit_id = '8' * 40 }
                        'MANUAL_PROMO_011_OWNER_COMMENT_WRONG_AUTHOR_REJECTED' { $pull.user.login = 'other-author' }
                        'MANUAL_PROMO_012_OWNER_COMMENT_ID_MISMATCH_REJECTED' { $githubReview.id = 72 }
                    }
                    $result = Test-ManualBaselinePromotionReadiness -PromotionRecord $promotion -AssessmentRecord $assessmentRecord `
                        -Manifest $manifest -PullRequest $pull -GitHubReview $githubReview -ExpectedRepository 'octaviordz/chimali' `
                        -AuthenticatedUser $authenticatedUser -ActualMergeCommit $mergeSha -ActualMergeTree $actualMergeTree `
                        -ExpectedOldIndexDigest $indexDigest -ActualOldIndexDigest $actualIndexDigest
                    if ($result.IsValid -eq $case.expected_valid) { $casePassed = $true }
                    else { $errorMsg = "Expected manual promotion readiness=$($case.expected_valid), errors=$($result.Errors -join '; ')" }
                }
                "changed-paths.json" {
                    if ($case.id -eq 'CHANGED_PATHS_001_COLLECTOR_RECEIPT_AND_OWNER_RESOLUTION') {
                        $fixtureScript = Join-Path $FixturesDir 'run-changed-paths-fixture.ps1'
                        $fixtureOutput = @(& pwsh -NoProfile -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                        $fixtureExit = $LASTEXITCODE
                        if ($fixtureExit -eq 0) { $casePassed = $true }
                        else { $errorMsg = "Lossless changed-path collector/resolver fixture failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                        break
                    }
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $pathsProvided = [bool]$case.paths_provided
                    [string[]]$changed = @()
                    if ($case.paths) { $changed = @($case.paths) }
                    $affectedModules = @(Get-AffectedTier1Modules -Policy $coveragePolicy -ChangedPaths $changed -ChangedPathsProvided $pathsProvided)
                    $expectedModules = @($case.expected_modules)
                    $tier2Matches = $true
                    if ($case.PSObject.Properties['expected_tier2_modules']) {
                        $tier2Rows = @(
                            [PSCustomObject]@{ module_path = ':core:database'; tier = 2; project_directory = 'core/database' },
                            [PSCustomObject]@{ module_path = ':core:common'; tier = 2; project_directory = 'core/common' },
                            [PSCustomObject]@{ module_path = ':app'; tier = 2; project_directory = 'app' },
                            [PSCustomObject]@{ module_path = ':core:bluetooth'; tier = 2; project_directory = 'core/bluetooth' },
                            [PSCustomObject]@{ module_path = ':core:ui'; tier = 2; project_directory = 'core/ui' }
                        )
                        if ($case.omit_configured_owner) { $tier2Rows = @($tier2Rows | Where-Object module_path -ne ':app') }
                        if ($case.duplicate_owner) { $tier2Rows += [PSCustomObject]@{ module_path = ':core:bluetooth'; tier = 2; project_directory = 'core/bluetooth' } }
                        if ($case.unsafe_owner_directory) { ($tier2Rows | Where-Object module_path -eq ':core:bluetooth' | Select-Object -First 1).project_directory = '../outside' }
                        $tier2Inventory = [PSCustomObject]@{ modules = $tier2Rows }
                        try {
                            $affectedTier2 = @(Get-AffectedTier2Modules -Policy $coveragePolicy -Inventory $tier2Inventory -ChangedPaths $changed -ChangedPathsProvided $pathsProvided)
                            $expectedTier2 = @($case.expected_tier2_modules)
                            $tier2Matches = (($affectedTier2 -join ',') -ceq ($expectedTier2 -join ','))
                            if (-not $tier2Matches) { $errorMsg = "Expected Tier 2 modules [$($expectedTier2 -join ',')], got [$($affectedTier2 -join ',')]" }
                            if ($case.expect_error) { $errorMsg = 'Expected Tier 2 ownership error, but selection succeeded'; $tier2Matches = $false }
                        } catch {
                            if ($case.expect_error -and $_.Exception.Message -like "*$($case.expect_error)*") { $tier2Matches = $true }
                            else { $errorMsg = "Unexpected Tier 2 ownership error: $($_.Exception.Message)"; $tier2Matches = $false }
                        }
                    }
                    if (($affectedModules -join ',') -ceq ($expectedModules -join ',') -and $tier2Matches) { $casePassed = $true }
                    elseif (-not $errorMsg) { $errorMsg = "Expected modules [$($expectedModules -join ',')], got [$($affectedModules -join ',')]" }
                }
                "promotion-identity.json" {
                    $promotion = Test-PromotionIdentity -Manifest $case.manifest -IntegratedTree $case.integrated_tree -IntegratedCommit $case.integrated_commit
                    if ($promotion.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($promotion.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected promotion error '$($case.expected_error)', got: $($promotion.Errors -join '; ')" }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid), got valid=$($promotion.IsValid). Errors: $($promotion.Errors -join '; ')"
                    }
                }
                "promotion.json" {
                    $promotion = Test-PromotionReadiness -Manifest $case.manifest -Decision $case.decision -IntegrationEvent $case.integration_event -Repository $case.repository -HeadSha $case.head_sha -BaseSha $case.base_sha
                    if ($promotion.IsValid -eq $case.expected_valid) {
                        if (-not $case.expected_error -or ($promotion.Errors -join '; ').Contains([string]$case.expected_error)) { $casePassed = $true }
                        else { $errorMsg = "Expected readiness error '$($case.expected_error)', got: $($promotion.Errors -join '; ')" }
                    } else {
                        $errorMsg = "Expected promotion ready=$($case.expected_valid), got ready=$($promotion.IsValid). Errors: $($promotion.Errors -join '; ')"
                    }
                }
                "target-recapture.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-target-recapture-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Protected target recapture fixture failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "accepted-target-refresh.json" {
                    $targetCommit = 'a' * 40
                    $targetTree = 'b' * 40
                    $runId = '00000000-0000-4000-8000-000000000701'
                    $oldRunId = '00000000-0000-4000-8000-000000000702'
                    $oldIndexDigest = 'c' * 64
                    $manifest = [PSCustomObject]@{
                        purpose = 'Comparison'
                        run_id = $runId
                        measurement_fingerprint = 'd' * 64
                        git = [PSCustomObject]@{ source_commit = $targetCommit; target_commit = $targetCommit; source_tree = $targetTree; clean_preflight = $true; clean_postflight = $true }
                        decisions = [PSCustomObject]@{ collection = 'Complete'; tests = 'Passed'; floors = 'Passed' }
                        harness = [PSCustomObject]@{ revision = 'e' * 40; clean = $true }
                    }
                    $decision = [PSCustomObject]@{
                        run_id = $runId; manifest_digest = 'f' * 64; baseline_refresh_ready = $true
                        decisions = [PSCustomObject]@{ collection = 'Complete'; tests = 'Passed'; floors = 'Passed'; baseline_refresh = 'Eligible' }
                    }
                    $oldIndex = [PSCustomObject]@{
                        run_id = $oldRunId; target_commit = $targetCommit; target_tree = $targetTree; tested_tree = $targetTree
                        bundle_digest = '1' * 64; provenance = 'ArchivedAcceptedRun'
                    }
                    $oldBaselineManifest = [PSCustomObject]@{
                        run_id = $oldRunId; git = [PSCustomObject]@{ source_commit = $targetCommit; source_tree = $targetTree }
                    }
                    $review = [PSCustomObject]@{
                        decision = 'ACCEPT'; review_type = 'AcceptedTargetRefresh'; repository = 'octaviordz/chimali'; authenticated_user = 'octaviordz'; permission = 'admin'
                        run_id = $runId; manifest_digest = 'f' * 64; bundle_digest = '2' * 64; target_commit = $targetCommit; target_tree = $targetTree; tested_tree = $targetTree
                        measurement_fingerprint = 'd' * 64; prior_index_digest = $oldIndexDigest; reason = 'Reviewed exact main target profile refresh'
                    }
                    if ([string]$case.id -like 'transformed_*' -or [string]$case.id -like 'reject_transformed_*') {
                        $testedCommit = '6' * 40; $testedTree = '7' * 40
                        $transform = [PSCustomObject]@{
                            schema_version = '1.0'; method = 'SingleAgpVersionCatalogUpgrade'; from_agp = '9.4.1'; to_agp = '9.5.1'
                            procedure = 'One-line version catalog change from AGP 9.4.1 to 9.5.1'; git_version = '2.51.0'; powershell_version = '7.5.4'
                            changed_path = 'gradle/libs.versions.toml'; original_commit = $targetCommit; tested_commit = $testedCommit
                            original_tree = $targetTree; tested_tree = $testedTree
                            original_file_sha256 = '8' * 64; tested_file_sha256 = '9' * 64; diff_sha256 = 'a' * 64; record_sha256 = ''
                        }
                        $transform.record_sha256 = Get-TargetTransformRecordDigest -Record $transform
                        $manifest.git.source_commit = $testedCommit; $manifest.git.source_tree = $testedTree
                        $manifest.git | Add-Member -MemberType NoteProperty -Name tested_tree -Value $testedTree -Force
                        $manifest.git | Add-Member -MemberType NoteProperty -Name original_target_commit -Value $targetCommit -Force
                        $manifest.git | Add-Member -MemberType NoteProperty -Name original_target_tree -Value $targetTree -Force
                        $manifest.git | Add-Member -MemberType NoteProperty -Name target_transform -Value $transform -Force
                        $review | Add-Member -MemberType NoteProperty -Name tested_tree -Value $testedTree -Force
                        $review | Add-Member -MemberType NoteProperty -Name target_transform_digest -Value $transform.record_sha256 -Force
                    }
                    if ([string]$case.id -like 'prior_transformed_*' -or [string]$case.id -like 'reject_prior_transformed_*') {
                        $priorTestedCommit = '8' * 40; $priorTestedTree = '9' * 40
                        $priorTransform = [PSCustomObject]@{
                            schema_version = '1.0'; method = 'SingleAgpVersionCatalogUpgrade'; from_agp = '9.4.1'; to_agp = '9.5.1'
                            procedure = 'One-line version catalog change from AGP 9.4.1 to 9.5.1'; git_version = '2.51.0'; powershell_version = '7.5.4'
                            changed_path = 'gradle/libs.versions.toml'; original_commit = $targetCommit; tested_commit = $priorTestedCommit
                            original_tree = $targetTree; tested_tree = $priorTestedTree
                            original_file_sha256 = '1' * 64; tested_file_sha256 = '2' * 64; diff_sha256 = '3' * 64; record_sha256 = ''
                        }
                        $priorTransform.record_sha256 = Get-TargetTransformRecordDigest -Record $priorTransform
                        $oldIndex.provenance = 'TransformedTargetComparison'
                        $oldIndex.tested_tree = $priorTestedTree
                        $oldIndex | Add-Member -MemberType NoteProperty -Name transform_record_digest -Value $priorTransform.record_sha256 -Force
                        $oldBaselineManifest.git.source_commit = $priorTestedCommit
                        $oldBaselineManifest.git.source_tree = $priorTestedTree
                        $oldBaselineManifest.git | Add-Member -MemberType NoteProperty -Name target_commit -Value $targetCommit -Force
                        $oldBaselineManifest.git | Add-Member -MemberType NoteProperty -Name original_target_commit -Value $targetCommit -Force
                        $oldBaselineManifest.git | Add-Member -MemberType NoteProperty -Name original_target_tree -Value $targetTree -Force
                        $oldBaselineManifest.git | Add-Member -MemberType NoteProperty -Name target_transform -Value $priorTransform -Force
                    }
                    switch ([string]$case.id) {
                        'reject_target_commit_mismatch' { $manifest.git.target_commit = '3' * 40 }
                        'reject_tree_mismatch' { $manifest.git.source_tree = '4' * 40 }
                        'reject_incomplete_collection' { $decision.decisions.collection = 'Incomplete' }
                        'reject_failed_tests' { $decision.decisions.tests = 'Failed' }
                        'reject_failed_floors' { $decision.decisions.floors = 'Failed' }
                        'reject_dirty_harness' { $manifest.harness.clean = $false }
                        'reject_candidate_as_harness' { $manifest.harness.revision = $targetCommit }
                        'reject_stale_index_digest' { $review.prior_index_digest = '5' * 64 }
                        'reject_review_manifest_digest' { $review.manifest_digest = '6' * 64 }
                        'reject_review_bundle_digest' { $review.bundle_digest = '7' * 64 }
                        'reject_review_target_identity' { $review.target_tree = '8' * 40 }
                        'reject_unauthorized_actor' { $review.permission = 'read' }
                        'reject_unaccepted_old_index' { $oldIndex.provenance = 'Candidate' }
                        'reject_wrong_run_purpose' { $manifest.purpose = 'Candidate' }
                        'reject_transformed_tested_commit_mismatch' { $manifest.git.target_transform.tested_commit = '5' * 40 }
                        'reject_transformed_review_digest_mismatch' { $review.target_transform_digest = '4' * 64 }
                        'reject_transformed_verifier_source_mismatch' { $manifest.git.source_commit = '5' * 40 }
                        'reject_transformed_verifier_tree_mismatch' { $manifest.git.source_tree = '5' * 40 }
                        'reject_transformed_verifier_original_target_mismatch' { $manifest.git.original_target_tree = '5' * 40 }
                        'reject_prior_transformed_tree_mismatch' { $oldBaselineManifest.git.source_tree = '4' * 40 }
                        'reject_prior_transformed_digest_mismatch' { $oldIndex.transform_record_digest = '5' * 64 }
                        'reject_prior_transformed_original_identity_mismatch' { $oldBaselineManifest.git.original_target_commit = '6' * 40 }
                    }
                    if ($case.PSObject.Properties['expected_source_valid']) {
                        $sourceCheck = Test-TargetBaselineRefreshSourceIdentity -Manifest $manifest -ExpectedTargetCommit $targetCommit -ExpectedTargetTree $targetTree
                        if ($sourceCheck.IsValid -ne [bool]$case.expected_source_valid) {
                            $errorMsg = "Expected transformed source identity valid=$($case.expected_source_valid), got valid=$($sourceCheck.IsValid). Errors: $($sourceCheck.Errors -join '; ')"
                            break
                        }
                    }
                    $refresh = Test-AcceptedTargetRefreshReadiness -Manifest $manifest -Decision $decision -ExistingIndex $oldIndex `
                        -ExistingBaselineManifest $oldBaselineManifest -ReviewRecord $review -ExpectedRepository 'octaviordz/chimali' `
                        -AuthenticatedUser 'octaviordz' -ExpectedTargetCommit $targetCommit -ExpectedTargetTree $targetTree `
                        -ExpectedOldIndexDigest $oldIndexDigest -ActualOldIndexDigest $oldIndexDigest -ActualBundleDigest ('2' * 64)
                    if ($refresh.IsValid -eq [bool]$case.expected) { $casePassed = $true }
                    else { $errorMsg = "Expected refresh ready=$($case.expected), got ready=$($refresh.IsValid). Errors: $($refresh.Errors -join '; ')" }
                }
                "dispatched-candidate.json" {
                    $fixtureScript = Join-Path $FixturesDir 'run-dispatched-candidate-fixture.ps1'
                    $fixtureOutput = @(& pwsh -NoProfile -ExecutionPolicy Bypass -File $fixtureScript -Case ([string]$case.id) -RepositoryRoot ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir '../..'))) 2>&1)
                    $fixtureExit = $LASTEXITCODE
                    if ($fixtureExit -eq 0) { $casePassed = $true }
                    else { $errorMsg = "Dispatched candidate binding fixture failed with exit $fixtureExit`: $($fixtureOutput -join ' ')" }
                }
                "remote-target-ref.json" {
                    $targetRef = ConvertTo-RemoteTargetRef -TargetRef $case.target_ref -RemoteName $case.remote_name
                    if ($targetRef.IsValid -eq $case.expected_valid -and $targetRef.Ref -eq $case.expected_ref) {
                        if (-not $case.expected_error -or $targetRef.Error -eq $case.expected_error) { $casePassed = $true }
                        else { $errorMsg = "Expected error '$($case.expected_error)', got '$($targetRef.Error)'" }
                    } else {
                        $errorMsg = "Expected valid=$($case.expected_valid) ref='$($case.expected_ref)', got valid=$($targetRef.IsValid) ref='$($targetRef.Ref)'"
                    }
                }
                "archive-lifecycle.json" {
                    $archEval = Test-ArchiveLifecycleCase -Case $case
                    if ($case.PSObject.Properties['expected_success']) {
                        if ($archEval.Success -eq $case.expected_success) {
                            if ($case.expected_error) {
                                $matched = $archEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) { $casePassed = $true }
                                else { $errorMsg = "Expected error matching '$($case.expected_error)', got: $($archEval.Errors -join '; ')" }
                            } else { $casePassed = $true }
                        } else {
                            $errorMsg = "Expected success=$($case.expected_success), got $($archEval.Success)"
                        }
                    } elseif ($case.PSObject.Properties['expected_promotion_allowed']) {
                        if ($archEval.PromotionAllowed -eq $case.expected_promotion_allowed) {
                            if ($case.expected_error) {
                                $matched = $archEval.Errors | Where-Object { $_ -like "*$($case.expected_error)*" }
                                if ($matched) { $casePassed = $true }
                                else { $errorMsg = "Expected error matching '$($case.expected_error)', got: $($archEval.Errors -join '; ')" }
                            } else { $casePassed = $true }
                        } else {
                            $errorMsg = "Expected promotion_allowed=$($case.expected_promotion_allowed), got $($archEval.PromotionAllowed)"
                        }
                    }
                }
                "measurement-runtime.json" {
                    $coveragePolicy = Read-SafeJson -Path (Join-Path $ScriptDir 'policy.json')
                    $runtime = New-FixtureMeasurementRuntime -Policy $coveragePolicy
                    $runtimeCheck = Test-MeasurementRuntime -Runtime $runtime -Policy $coveragePolicy
                    $harnessDigests = [ordered]@{}
                    foreach ($harnessPath in @($coveragePolicy.harness_requirements.required_files)) { $harnessDigests[$harnessPath] = 'f' * 64 }
                    $toolchain = [PSCustomObject]@{
                        java = $runtime.gradle_daemon.java_runtime_version; gradle = '9.6.0'; android_gradle_plugin = '9.4.1'
                        kotlin = '2.3.21'; jacoco = '0.8.15'; runtime = $runtime; launcher_java = '25.0.5'
                    }
                    $device = [PSCustomObject]@{ api_level = '35'; abi = 'x86_64' }
                    $fingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $toolchain -Device $device -HarnessFileDigests ([PSCustomObject]$harnessDigests)
                    $toolchain.launcher_java = '17.0.12'
                    $launcherOnlyFingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $toolchain -Device $device -HarnessFileDigests ([PSCustomObject]$harnessDigests)
                    $runtime.host_test_jvms[0].java_version = '22'
                    $changedRuntimeCheck = Test-MeasurementRuntime -Runtime $runtime -Policy $coveragePolicy
                    $toolchain.runtime = $runtime
                    $changedRuntimeFingerprint = Get-MeasurementFingerprint -Policy $coveragePolicy -Toolchain $toolchain -Device $device -HarnessFileDigests ([PSCustomObject]$harnessDigests)
                    if ($runtimeCheck.IsValid -and $fingerprint -ceq $launcherOnlyFingerprint -and
                        -not $changedRuntimeCheck.IsValid -and $fingerprint -cne $changedRuntimeFingerprint) {
                        $casePassed = $true
                    } else {
                        $errorMsg = 'Launcher-only changes must preserve fingerprint; changed measured JVM identity must fail policy validation and change fingerprint'
                    }
                }
                default {
                    $errorMsg = "No handler registered for $($file.Name); fixture suites must fail rather than skip"
                }
            }
        } catch {
            $errorMsg = "Exception during test execution: $_"
        }

        if ($casePassed) {
            $totalPassed++
            Write-Host "  [PASS] $($case.id) - $($case.description)" -ForegroundColor Green
            $results += [PSCustomObject]@{
                ID = $case.id
                Status = "PASS"
                Description = $case.description
                Notes = ""
            }
        } else {
            $totalFailed++
            Write-Host "  [FAIL] $($case.id) - $($case.description)" -ForegroundColor Red
            Write-Host "         Reason: $errorMsg" -ForegroundColor DarkRed
            $results += [PSCustomObject]@{
                ID = $case.id
                Status = "FAIL"
                Description = $case.description
                Notes = $errorMsg
            }
        }
    }
}

Write-Host "`nTest Summary: $totalPassed passed, $totalFailed failed" -ForegroundColor $(if ($totalFailed -eq 0 -and $totalPassed -gt 0) { "Green" } else { "Red" })

if (($totalPassed + $totalFailed) -eq 0) {
    Write-Error "Zero test cases were selected or executed (SpecificCase='$SpecificCase', Pattern='$FixturePattern')"
    exit 1
}

if ($totalFailed -gt 0) {
    exit 1
}
exit 0
