# Read-only local VCC validation. Does not install, delete, or change assets.
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$ProjectPath,
    [Parameter(Mandatory=$true)][string]$PreviewPath,
    [ValidateSet('PreInstall','PostInstall','Rollback')][string]$Phase = 'PreInstall'
)
$ErrorActionPreference = 'Stop'
$PackageId = 'com.storiesofyggdrasil.osc'
$PackageVersion = '0.5.12-qol.5'
$ScriptName = 'StoriesOfYggdrasilOSCContactSystem.cs'
$script:Failures = 0
$script:Warnings = 0
function Report([string]$Status, [string]$Message) {
    Write-Host "[$Status] $Message"
    if ($Status -eq 'FAIL') { $script:Failures++ }
    if ($Status -eq 'WARN') { $script:Warnings++ }
}
function JsonFile([string]$Path) {
    Get-Content -LiteralPath $Path -Raw | ConvertFrom-Json
}
function Prop($Object, [string]$Name) {
    if ($null -ne $Object) {
        $p = $Object.PSObject.Properties[$Name]
        if ($null -ne $p) { return $p.Value }
    }
    return $null
}
function VpmVersion($Manifest, [string]$Id) {
    foreach ($group in @('locked','dependencies')) {
        $item = Prop (Prop $Manifest $group) $Id
        if ($item -is [string]) { return $item }
        $version = Prop $item 'version'
        if ($version) { return [string]$version }
    }
    return $null
}
function StreamHash($Stream) {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($sha.ComputeHash($Stream))).Replace('-','').ToLowerInvariant() }
    finally { $sha.Dispose() }
}
try {
    $project = (Resolve-Path -LiteralPath $ProjectPath).Path
    $preview = (Resolve-Path -LiteralPath $PreviewPath).Path
    $assets = Join-Path $project 'Assets'
    $packages = Join-Path $project 'Packages'
    $projectVersion = Join-Path $project 'ProjectSettings/ProjectVersion.txt'
    if (!(Test-Path -LiteralPath $assets -PathType Container) -or !(Test-Path -LiteralPath $packages -PathType Container) -or !(Test-Path -LiteralPath $projectVersion -PathType Leaf)) {
        throw 'ProjectPath is not a Unity project root.'
    }
    Write-Host "SoY QoL.5 | $Phase | $project"
    $unity = [regex]::Match((Get-Content -LiteralPath $projectVersion -Raw),'(?m)^m_EditorVersion:\s*(\S+)').Groups[1].Value
    if ($unity -eq '2022.3.22f1') { Report PASS "Unity $unity" } else { Report FAIL "Unity '$unity'; controlled test requires 2022.3.22f1." }
    $vpmPath = Join-Path $packages 'vpm-manifest.json'
    $vpm = $null
    if (Test-Path -LiteralPath $vpmPath) { $vpm = JsonFile $vpmPath } else { Report FAIL 'Missing VCC vpm-manifest.json.' }
    $sdkManifest = Join-Path $packages 'com.vrchat.avatars/package.json'
    $sdk = if (Test-Path -LiteralPath $sdkManifest) { (JsonFile $sdkManifest).version } else { $null }
    $sdkDeclared = VpmVersion $vpm 'com.vrchat.avatars'
    if ($sdk -eq '3.10.5' -and $sdkDeclared -eq '3.10.5') { Report PASS 'Avatars SDK 3.10.5 installed and VPM version agrees.' }
    else { Report FAIL "SDK installed='$sdk', VPM='$sdkDeclared'. Restore exact 3.10.5 in VCC before the controlled test." }

    $zipName = "$PackageId-$PackageVersion.zip"
    $zipPath = Join-Path $preview $zipName
    $hashPath = "$zipPath.sha256"
    $folder = Join-Path $preview $PackageId
    $manifestPath = Join-Path $folder 'package.json'
    $sourcePath = Join-Path $folder "Editor/$ScriptName"
    $asmPath = Join-Path $folder 'Editor/StoriesOfYggdrasil.OSC.Editor.asmdef'
    foreach ($required in @($zipPath,$hashPath,$manifestPath,$sourcePath,$asmPath)) {
        if (!(Test-Path -LiteralPath $required -PathType Leaf)) { throw "Missing preview payload: $required" }
    }
    $expected = ((Get-Content -LiteralPath $hashPath -Raw).Trim() -split '\s+')[0].ToLowerInvariant()
    $actual = (Get-FileHash -LiteralPath $zipPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($expected -match '^[0-9a-f]{64}$' -and $expected -eq $actual) { Report PASS 'Archive SHA-256 matches sidecar.' }
    else { Report FAIL 'Archive checksum mismatch.' }
    $manifest = JsonFile $manifestPath
    if ($manifest.name -eq $PackageId -and $manifest.version -eq $PackageVersion) { Report PASS 'Expected VPM package identity.' }
    else { Report FAIL 'Unexpected package identity/version.' }
    $asm = JsonFile $asmPath
    if (@($asm.includePlatforms).Count -eq 1 -and $asm.includePlatforms[0] -eq 'Editor') { Report PASS 'Editor-only assembly definition.' }
    else { Report FAIL 'Unexpected assembly platform configuration.' }
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archive = [System.IO.Compression.ZipFile]::OpenRead($zipPath)
    try {
        $archiveEntries = @($archive.Entries | Where-Object { $_.Name })
        $files = @(Get-ChildItem -LiteralPath $folder -Recurse -File -Force)
        if ($archiveEntries.Count -ne $files.Count) { Report FAIL 'Extracted package file count differs from ZIP.' }
        $seen = @{}
        foreach ($entry in $archiveEntries) {
            $name = $entry.FullName
            if ($name -match '(^/|\\|(^|/)\.\.(/|$)|:)' -or $seen.ContainsKey($name)) { throw "Unsafe or duplicate ZIP path: $name" }
            $seen[$name] = $true
            $file = Join-Path $folder $name
            if (!(Test-Path -LiteralPath $file -PathType Leaf)) { Report FAIL "Missing extracted file: $name"; continue }
            $stream = $entry.Open()
            try { $entryHash = StreamHash $stream } finally { $stream.Dispose() }
            if ($entryHash -ne (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()) { Report FAIL "Extracted bytes differ: $name" }
        }
        if (@($archiveEntries | Where-Object { $_.FullName -like '*.cs' }).Count -ne 1) { Report FAIL 'Expected exactly one package C# source.' }
    } finally { $archive.Dispose() }
    if ($script:Failures -eq 0) { Report PASS 'Package folder matches verified ZIP.' }
    $sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash
    $legacy = @(Get-ChildItem -LiteralPath $assets -Recurse -File -Filter '*.cs' | Where-Object {
        $_.BaseName -like 'StoriesOfYggdrasilOSCContactSystem*' -or
        (Select-String -LiteralPath $_.FullName -Pattern '\bclass\s+StoriesOfYggdrasilOSCContactSystem\b' -Quiet)
    })
    foreach ($copy in $legacy) { Write-Host "Legacy source: $($copy.FullName)" }
    $installedDir = Join-Path $packages $PackageId
    $installedManifest = Join-Path $installedDir 'package.json'
    $installedSource = Join-Path $installedDir "Editor/$ScriptName"
    $declared = VpmVersion $vpm $PackageId
    $unityManifestPath = Join-Path $packages 'manifest.json'
    $unityDeclared = if (Test-Path -LiteralPath $unityManifestPath) { Prop (Prop (JsonFile $unityManifestPath) 'dependencies') $PackageId } else { $null }
    $other = @(Get-ChildItem -LiteralPath $packages -Recurse -File -Filter 'StoriesOfYggdrasilOSCContactSystem*.cs' | Where-Object { $_.FullName -ne $installedSource })
    foreach ($copy in $other) { Report FAIL "Additional package source: $($copy.FullName)" }
    $packagePresent = (Test-Path -LiteralPath $installedDir) -or ($null -ne $declared) -or ($null -ne $unityDeclared)
    switch ($Phase) {
        'PreInstall' {
            if ($legacy.Count -ne 0) { Report FAIL 'Legacy scripts remain. Close Unity, back up project, move only scripts and their .meta outside project.' }
            else { Report PASS 'No legacy source in Assets.' }
            if ($packagePresent) { Report FAIL 'Package already present or declared. Use PostInstall or a clean duplicate project.' }
            else { Report PASS 'No existing SoY VCC package detected.' }
        }
        'PostInstall' {
            if ($legacy.Count -ne 0) { Report FAIL 'Duplicate legacy source in Assets.' } else { Report PASS 'No legacy source in Assets.' }
            if (!(Test-Path -LiteralPath $installedManifest) -or !(Test-Path -LiteralPath $installedSource)) { Report FAIL 'Installed embedded VCC package not found; an external/cache package cannot be verified by this probe.' }
            else {
                $installed = JsonFile $installedManifest
                if ($installed.name -eq $PackageId -and $installed.version -eq $PackageVersion -and $declared -eq $PackageVersion) { Report PASS 'Installed VCC manifest and lock agree.' }
                else { Report FAIL "Installed version/lock mismatch: $($installed.version) / $declared" }
                if ((Get-FileHash -LiteralPath $installedSource -Algorithm SHA256).Hash -eq $sourceHash) { Report PASS 'Installed editor source matches preview.' }
                else { Report FAIL 'Installed editor source differs from preview.' }
            }
        }
        'Rollback' {
            if ($packagePresent) { Report FAIL 'VCC package still present or declared. Remove using VCC first.' }
            else { Report PASS 'VCC package absent.' }
            if ($legacy.Count -eq 1) { Report PASS 'Exactly one legacy script restored.' }
            else { Report FAIL "Expected one restored legacy script; found $($legacy.Count)." }
        }
    }
    Report WARN 'Read-only filesystem checks only: Unity compilation, actual SDK assembly resolution, runtime and generated-asset preservation require manual validation.'
} catch {
    Report FAIL $_.Exception.Message
}
Write-Host "RESULT: $($script:Failures) failure(s), $($script:Warnings) warning(s)"
if ($script:Failures -gt 0) { Write-Host 'CHECK_PASSED=NO'; exit 1 }
Write-Host 'CHECK_PASSED=YES (filesystem checks only)'
exit 0
