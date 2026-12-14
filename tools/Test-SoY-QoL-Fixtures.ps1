param([Parameter(Mandatory=$true)][string]$PreviewPath)
$ErrorActionPreference = 'Stop'
$root = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
$probe = Join-Path $PSScriptRoot 'Test-SoY-QoL.ps1'
$id = 'com.storiesofyggdrasil.osc'
$project = Join-Path $root 'Project'
function Put([string]$p,[string]$content) {
    New-Item -ItemType Directory -Path (Split-Path -Parent $p) -Force | Out-Null
    Set-Content -LiteralPath $p -Value $content -Encoding utf8
}
function Run([string]$phase,[int]$expected) {
    & pwsh -NoProfile -File $probe -ProjectPath $project -PreviewPath $PreviewPath -Phase $phase
    if ($LASTEXITCODE -ne $expected) { throw "$phase returned $LASTEXITCODE expected $expected" }
}
try {
    New-Item -ItemType Directory -Path (Join-Path $project 'Assets') -Force | Out-Null
    Put (Join-Path $project 'ProjectSettings/ProjectVersion.txt') 'm_EditorVersion: 2022.3.22f1'
    Put (Join-Path $project 'Packages/com.vrchat.avatars/package.json') '{"name":"com.vrchat.avatars","version":"3.10.5"}'
    $vpm = Join-Path $project 'Packages/vpm-manifest.json'
    Put $vpm '{"locked":{"com.vrchat.avatars":{"version":"3.10.5"}}}'
    Run PreInstall 0
    $old = Join-Path $project 'Assets/OldEditor.cs'
    Put $old 'public class StoriesOfYggdrasilOSCContactSystem {}'
    Run PreInstall 1
    Remove-Item -LiteralPath $old
    Copy-Item -LiteralPath (Join-Path $PreviewPath $id) -Destination (Join-Path $project "Packages/$id") -Recurse
    Put $vpm '{"locked":{"com.vrchat.avatars":{"version":"3.10.5"},"com.storiesofyggdrasil.osc":{"version":"0.5.12-qol.5"}}}'
    Run PostInstall 0
    Put $old 'public class StoriesOfYggdrasilOSCContactSystem {}'
    Run PostInstall 1
    Remove-Item -LiteralPath (Join-Path $project "Packages/$id") -Recurse
    Put $vpm '{"locked":{"com.vrchat.avatars":{"version":"3.10.5"}}}'
    Run Rollback 0
    Put (Join-Path $project 'Packages/com.vrchat.avatars/package.json') '{"name":"com.vrchat.avatars","version":"3.10.4"}'
    Run Rollback 1
    Write-Host 'All six synthetic local validation cases passed.'
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force
}
# Negative fixture exit codes have been explicitly asserted; do not propagate the last expected failure.
exit 0
