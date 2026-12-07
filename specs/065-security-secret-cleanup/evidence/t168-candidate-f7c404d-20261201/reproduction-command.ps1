$packetRoot = $PSScriptRoot
$repositoryRoot = (Resolve-Path (Join-Path $packetRoot '..\..\..\..')).Path
$harness = Join-Path $packetRoot 'trusted-harness'
$candidate = Join-Path $packetRoot 'candidate-run\5630134f-5f2c-478c-801e-b3d4975b0433'
$targetRoot = Join-Path $repositoryRoot 'specs\065-security-secret-cleanup\evidence\t162-retained-candidate-54e341fc-20261201\published-baseline'
$assessment = Join-Path 'D:\temp' ('sec065-t168-assessment-replay-' + [guid]::NewGuid().ToString())
& (Join-Path $harness 'tools\coverage\resolve-accepted-baseline.ps1') -EvidenceRoot $targetRoot -CandidateBundle $candidate -ExpectedTargetCommit 'f1fd56baf8641cea99edc7fafa8725fdda21044c' -ComparisonOnlyTransformedTarget
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& (Join-Path $harness 'tools\coverage\verify.ps1') -RunBundle $candidate -ComparisonBundle (Join-Path $targetRoot 'runs\5826020c-430c-4dc2-82cd-3bee8014a5ae') -AcceptedBaselineIndexPath (Join-Path $targetRoot 'baselines\current.json') -PolicyPath (Join-Path $harness 'tools\coverage\policy.json') -ChangedPathsFile (Join-Path $candidate 'changed-paths.txt') -OutputDirectory $assessment -ComparisonOnlyTransformedTarget
exit $LASTEXITCODE

