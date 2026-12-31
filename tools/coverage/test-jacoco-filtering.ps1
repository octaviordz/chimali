[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$JacocoCoreJar,
    [Parameter(Mandatory = $true)][string]$JacocoReportJar,
    [Parameter(Mandatory = $true)][string[]]$AsmJars,
    [string]$JavaHome = $env:JAVA_HOME,
    [string]$TempRoot = (Join-Path (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path '.tmp')
)

$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($JavaHome)) { throw 'Set JAVA_HOME or pass -JavaHome to a JDK with javac and java.' }
foreach ($required in @($JacocoCoreJar, $JacocoReportJar) + @($AsmJars)) {
    if (-not (Test-Path -LiteralPath $required -PathType Leaf)) { throw "Required JaCoCo/ASM jar is missing: $required" }
}
$javac = Join-Path $JavaHome 'bin/javac.exe'
$java = Join-Path $JavaHome 'bin/java.exe'
if (-not (Test-Path $javac -PathType Leaf) -or -not (Test-Path $java -PathType Leaf)) { throw "JDK tools were not found under $JavaHome" }
$tempRootCanonical = [System.IO.Path]::GetFullPath($TempRoot)
New-Item -ItemType Directory -Path $tempRootCanonical -Force | Out-Null
$root = Join-Path $tempRootCanonical ("chimali-jacoco-filtering-" + [guid]::NewGuid().ToString('N'))
$classpath = (@($JacocoCoreJar, $JacocoReportJar) + @($AsmJars) -join [System.IO.Path]::PathSeparator)
try {
    $source = Join-Path $root 'src/sample'
    $classes = Join-Path $root 'classes'
    $runner = Join-Path $root 'runner'
    New-Item -ItemType Directory -Path $source, $classes, $runner -Force | Out-Null
    @'
package sample;
public final class Plain {
    public static int answer() { return 42; }
}
'@ | Set-Content -LiteralPath (Join-Path $source 'Plain.java') -Encoding ascii
    @'
@Deprecated
package sample;
'@ | Set-Content -LiteralPath (Join-Path $source 'package-info.java') -Encoding ascii
    @'
import java.io.File;
import org.jacoco.core.analysis.Analyzer;
import org.jacoco.core.analysis.CoverageBuilder;
import org.jacoco.core.data.ExecutionDataStore;
import org.jacoco.report.DirectorySourceFileLocator;
import org.jacoco.report.xml.XMLFormatter;
public final class AnalyzerProbe {
    public static void main(String[] args) throws Exception {
        File input = new File(args[0]);
        long files;
        try (var paths = java.nio.file.Files.walk(input.toPath())) {
            files = paths.filter(path -> path.toString().endsWith(".class")).count();
        }
        CoverageBuilder builder = new CoverageBuilder();
        int visited = new Analyzer(new ExecutionDataStore(), builder).analyzeAll(input);
        if (files != 2 || visited != 2 || builder.getClasses().size() != 1 ||
                !builder.getClasses().iterator().next().getName().equals("sample/Plain") ||
                builder.getClasses().iterator().next().getInstructionCounter().getTotalCount() == 0) {
            throw new IllegalStateException("Unexpected JaCoCo filtering result: inputs=" + files +
                    ", visited=" + visited + ", reportClasses=" + builder.getClasses().size());
        }
        try (var xml = java.nio.file.Files.newOutputStream(java.nio.file.Path.of(args[1]))) {
            var visitor = new XMLFormatter().createVisitor(xml);
            visitor.visitInfo(java.util.List.of(), java.util.List.of());
            visitor.visitBundle(builder.getBundle("fixture"), new DirectorySourceFileLocator(new File(args[2]), "UTF-8", 4));
            visitor.visitEnd();
        }
        String report = java.nio.file.Files.readString(java.nio.file.Path.of(args[1]));
        if (!report.contains("sample/Plain") || report.contains("sample/package-info")) {
            throw new IllegalStateException("JaCoCo XML class set did not filter package-info.class");
        }
        System.out.println("PASS: input class files=" + files + "; Analyzer visited=" + visited +
                "; report classes=" + builder.getClasses().size() +
                "; generated JaCoCo XML contains Plain and filters package-info.class");
    }
}
'@ | Set-Content -LiteralPath (Join-Path $runner 'AnalyzerProbe.java') -Encoding ascii
    & $javac -d $classes (Join-Path $source 'Plain.java') (Join-Path $source 'package-info.java')
    if ($LASTEXITCODE -ne 0) { throw "javac failed with exit code $LASTEXITCODE" }
    & $javac -cp $classpath -d $runner (Join-Path $runner 'AnalyzerProbe.java')
    if ($LASTEXITCODE -ne 0) { throw "javac for JaCoCo probe failed with exit code $LASTEXITCODE" }
    & $java -cp (@($runner, $classes, $classpath) -join [System.IO.Path]::PathSeparator) AnalyzerProbe $classes (Join-Path $root 'report.xml') (Join-Path $root 'src')
    if ($LASTEXITCODE -ne 0) { throw "JaCoCo filtering probe failed with exit code $LASTEXITCODE" }

    # Feed real compiled inputs and JaCoCo-generated XML through the same sealed
    # report-input verifier used by capture and comparison.
    . (Join-Path $PSScriptRoot 'coverage-common.ps1')
    $bundle = Join-Path $root 'bundle'
    $moduleReport = Join-Path $bundle 'reports/modules/core_common.xml'
    $repoReport = Join-Path $bundle 'reports/repository.xml'
    New-Item -ItemType Directory -Path (Split-Path $moduleReport) -Force | Out-Null
    Copy-Item -LiteralPath (Join-Path $root 'report.xml') -Destination $moduleReport
    Copy-Item -LiteralPath (Join-Path $root 'report.xml') -Destination $repoReport
    $byteSpecs = @(
        @{ id='sample/Plain.class'; file=(Join-Path $classes 'sample/Plain.class'); source='src/sample/Plain.java'; included=$true; covered=0; missed=5 },
        @{ id='sample/package-info.class'; file=(Join-Path $classes 'sample/package-info.class'); source='src/sample/package-info.java'; included=$false; covered=0; missed=0 }
    )
    $sourceInputs = @()
    $classInputs = @()
    foreach ($spec in $byteSpecs) {
        $bytes = [System.IO.File]::ReadAllBytes($spec.file)
        $sha = [System.Security.Cryptography.SHA256]::Create()
        try { $hash = ([Convert]::ToHexString($sha.ComputeHash($bytes))).ToLowerInvariant() } finally { $sha.Dispose() }
        $sourceFile = Join-Path $root $spec.source
        $sourceSha = Get-FileSha256 -Path $sourceFile
        $sourceSnapshotPath = "build/reports/hdk-coverage/source-inputs/core_common/compileAndroidMain/$($spec.source)"
        $sourceInputs += [PSCustomObject]@{ source_path=$spec.source; sha256=$sourceSha; snapshot_path=$sourceSnapshotPath }
        $classInputs += [PSCustomObject]@{
            class_id=$spec.id; sha256=$hash; jacoco_class_id=(Get-JaCoCoClassIdFromBytes -Bytes $bytes); report_included=$spec.included
            instruction=[PSCustomObject]@{ covered=$spec.covered; missed=$spec.missed; total=($spec.covered + $spec.missed) }
            module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain'); compiler_task=':core:common:compileAndroidMain'
            source_path="core/common/$($spec.source)"; source_sha256=$sourceSha; source_file_name=[IO.Path]::GetFileName($sourceFile)
            source_mapping_kind='SourceFile'; source_owner_class_id=''; source_snapshot_path=$sourceSnapshotPath
            output_directory='build/classes/java/main'; class_file_path="build/classes/java/main/$($spec.id)"
            staged_path="build/reports/hdk-coverage/compiled-inputs/core_common/$($spec.id)"
        }
    }
    $snapshotPath = Join-Path $bundle 'compiled-class-inputs.zip'
    $snapshot = [System.IO.Compression.ZipFile]::Open($snapshotPath, [System.IO.Compression.ZipArchiveMode]::Create)
    try {
        for ($i = 0; $i -lt $byteSpecs.Count; $i++) {
            $entry = $snapshot.CreateEntry($classInputs[$i].staged_path, [System.IO.Compression.CompressionLevel]::Optimal)
            $outStream = $entry.Open(); $inStream = [System.IO.File]::OpenRead($byteSpecs[$i].file)
            try { $inStream.CopyTo($outStream) } finally { $inStream.Dispose(); $outStream.Dispose() }
        }
    } finally { $snapshot.Dispose() }
    $sourceSnapshotPath = Join-Path $bundle 'source-inputs.zip'
    $sourceSnapshot = [System.IO.Compression.ZipFile]::Open($sourceSnapshotPath, [System.IO.Compression.ZipArchiveMode]::Create)
    try {
        foreach ($sourceInput in $sourceInputs) {
            $entry = $sourceSnapshot.CreateEntry($sourceInput.snapshot_path, [System.IO.Compression.CompressionLevel]::Optimal)
            $outStream = $entry.Open(); $inStream = [System.IO.File]::OpenRead((Join-Path $root $sourceInput.source_path))
            try { $inStream.CopyTo($outStream) } finally { $inStream.Dispose(); $outStream.Dispose() }
        }
    } finally { $sourceSnapshot.Dispose() }
    $xmlDigest = Get-FileSha256 -Path $moduleReport
    $moduleInput = [PSCustomObject]@{
        module_path=':core:common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain')
        compiler_source_inputs=@([PSCustomObject]@{ task_path=':core:common:compileAndroidMain'; source_files=$sourceInputs })
        compiler_output_directories=@([PSCustomObject]@{ task_path=':core:common:compileAndroidMain'; output_directories=@('build/classes/java/main') })
        report_path='reports/modules/core_common.xml'; report_digest=$xmlDigest
        class_input_digest=(Get-ReportInputClassDigest -ClassInputs $classInputs); class_count=$classInputs.Count; class_inputs=$classInputs
    }
    $repoClassInputs = @($classInputs | ForEach-Object { $_ | Select-Object * })
    $repoInput = [PSCustomObject]@{
        report_path='reports/repository.xml'; report_digest=(Get-FileSha256 -Path $repoReport)
        class_input_digest=(Get-ReportInputClassDigest -ClassInputs $repoClassInputs); class_count=$repoClassInputs.Count; class_inputs=$repoClassInputs
    }
    $inputDocument = [PSCustomObject]@{ schema_version='3.0'; analysis_scope='RepositoryClassesModuleLocalExecutionV1'; analyzer_identity='jacoco-0.8.15'; modules=@($moduleInput); repository=$repoInput }
    $inputPath = Join-Path $bundle 'report-inputs.json'
    $inputDocument | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $inputPath -Encoding utf8
    $counter = [PSCustomObject]@{
        analyzer_identity='jacoco-0.8.15'; report_inputs_digest=(Get-FileSha256 -Path $inputPath)
        modules=@([PSCustomObject]@{ module_path=':core:common'; report_digest=$xmlDigest; class_input_digest=$moduleInput.class_input_digest; instruction=[PSCustomObject]@{ covered=0; missed=5; total=5 } })
        repository=[PSCustomObject]@{ report_digest=$repoInput.report_digest; class_input_digest=$repoInput.class_input_digest; instruction=[PSCustomObject]@{ covered=0; missed=5; total=5 } }
    }
    $retained = @(
        [PSCustomObject]@{ class_id='sample/Plain.class'; sha256=$classInputs[0].sha256 },
        [PSCustomObject]@{ class_id='sample/package-info.class'; sha256=$classInputs[1].sha256 }
    )
    $inventory = [PSCustomObject]@{ modules=@([PSCustomObject]@{
        module_path=':core:common'; project_directory='core/common'; selected_variant='androidMain'; compiler_tasks=@(':core:common:compileAndroidMain')
        output_directories=@('build/classes/java/main'); retained_classes=$retained
    }) }
    $manifest = [PSCustomObject]@{ artifacts=@(
        [PSCustomObject]@{ path='compiled-class-inputs.zip'; sha256=(Get-FileSha256 -Path $snapshotPath) },
        [PSCustomObject]@{ path='source-inputs.zip'; sha256=(Get-FileSha256 -Path $sourceSnapshotPath) },
        [PSCustomObject]@{ path='report-inputs.json'; sha256=(Get-FileSha256 -Path $inputPath) },
        [PSCustomObject]@{ path='reports/modules/core_common.xml'; sha256=$xmlDigest },
        [PSCustomObject]@{ path='reports/repository.xml'; sha256=$repoInput.report_digest }
    ) }
    $verified = Test-ReportInputInventory -BundlePath $bundle -Manifest $manifest -Counters $counter -Inventory $inventory
    if (-not $verified.IsValid) { throw "Actual compiled-class/report-input verifier fixture failed: $($verified.Errors -join '; ')" }
    Write-Output 'PASS: actual compiled classes, JaCoCo XML class names/counters, retained bytes and verifier bindings agree'
} finally {
    if (Test-Path -LiteralPath $root) {
        $resolvedRoot = [System.IO.Path]::GetFullPath($root)
        if ([System.IO.Path]::GetDirectoryName($resolvedRoot) -cne $tempRootCanonical -or
            [System.IO.Path]::GetFileName($resolvedRoot) -notlike 'chimali-jacoco-filtering-*') {
            throw "Refusing to remove unexpected JaCoCo probe path: $resolvedRoot"
        }
        Remove-Item -LiteralPath $resolvedRoot -Recurse -Force
    }
}
