#Requires -Version 7.2
[CmdletBinding()]
param(
    [ValidatePattern('^[a-z0-9](?:[a-z0-9-]{0,46}[a-z0-9])?$')]
    [string] $RunName = 'private-preview',

    [ValidatePattern('^[0-9A-Za-z][0-9A-Za-z.+-]{0,63}$')]
    [string] $ProductVersion = '0.3.0-dev'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
$source = & git -C $repo rev-parse --verify HEAD
if ($LASTEXITCODE -ne 0 -or $source -cnotmatch '^[0-9a-f]{40}$') { throw 'The source revision could not be identified.' }
$changes = @(& git -C $repo status --porcelain --untracked-files=no)
if ($LASTEXITCODE -ne 0 -or $changes.Count -ne 0) { throw 'Use a clean tracked source checkout.' }
$extraSources = @(& git -C $repo ls-files --others --exclude-standard -- src legal LICENSE.txt)
if ($LASTEXITCODE -ne 0 -or $extraSources.Count -ne 0) { throw 'The source directory contains untracked inputs.' }

$project = Join-Path $repo 'src/ThirdLife.UI/ThirdLife.UI.csproj'
$parent = Join-Path $repo 'TestResults/development-preview'
$path = Join-Path $parent "$RunName-$($source.Substring(0, 8))"
if (Test-Path -LiteralPath $path) { throw 'Choose an unused development preview run name.' }
New-Item -ItemType Directory -Path $path | Out-Null
$payload = Join-Path $path 'payload'

# Bind the canonical legal inputs from the clean source before producing any payload.
$sbom = Join-Path $path 'thirdlife-development-preview.cdx.json'
& (Join-Path $PSScriptRoot 'generate-sbom.ps1') -OutputPath $sbom -SourceRevision $source -ProductVersion $ProductVersion
$sbomDigest = (Get-FileHash -LiteralPath $sbom -Algorithm SHA256).Hash.ToLowerInvariant()

# Use fresh build intermediates even if this checkout has existing developer outputs.
$build = Join-Path $path 'build'
& dotnet restore $project --locked-mode --artifacts-path $build
if ($LASTEXITCODE -ne 0) { throw 'Locked restore failed.' }
# A serial build avoids duplicate project instances writing the same output.
& dotnet publish $project -c Release --no-restore --self-contained false -m:1 `
    -p:BuildInParallel=false -p:UseAppHost=true -p:DebugSymbols=false -p:DebugType=None `
    "-p:InformationalVersion=$ProductVersion" "-p:PathMap=$repo=/_/ThirdLife" --artifacts-path $build -o $payload
if ($LASTEXITCODE -ne 0) { throw 'Development publish failed.' }

[string[]] $entries = @(Get-ChildItem -LiteralPath $payload -File -Recurse | ForEach-Object {
    [IO.Path]::GetRelativePath($payload, $_.FullName).Replace([IO.Path]::DirectorySeparatorChar, [char]'/')
})
[Array]::Sort($entries, [StringComparer]::Ordinal)
if ($entries -match '\.pdb$') { throw 'The development payload contains debugging symbols.' }
$archive = Join-Path $path 'thirdlife-development-preview-x64.zip'
$stream = [IO.File]::Open($archive, [IO.FileMode]::CreateNew)
try {
    $zip = [IO.Compression.ZipArchive]::new($stream, [IO.Compression.ZipArchiveMode]::Create, $true)
    try {
        foreach ($name in $entries) {
            $entry = $zip.CreateEntry($name, [IO.Compression.CompressionLevel]::Optimal)
            $entry.LastWriteTime = [DateTimeOffset]::new(1980, 1, 1, 0, 0, 0, [TimeSpan]::Zero)
            $memberStream = $entry.Open()
            try {
                $sourceStream = [IO.File]::OpenRead((Join-Path $payload $name))
                try { $sourceStream.CopyTo($memberStream) } finally { $sourceStream.Dispose() }
            } finally { $memberStream.Dispose() }
        }
    } finally { $zip.Dispose() }
} finally { $stream.Dispose() }

$archiveDigest = (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash.ToLowerInvariant()
$python = Join-Path $repo '.venv/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    $python = (Get-Command python -ErrorAction Stop).Source
}
$verifier = Join-Path $repo 'tools/verify_development_package.py'
& $python $verifier $path --source $source --archive-sha256 $archiveDigest --sbom-sha256 $sbomDigest --write-receipt
if ($LASTEXITCODE -ne 0) { throw 'Development payload verification failed.' }
Get-Content -LiteralPath (Join-Path $path 'development-package-manifest.json') -Raw
