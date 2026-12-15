$ErrorActionPreference = 'Stop'
$destination = Join-Path $env:LOCALAPPDATA 'Sentinel\bin'
$source = Join-Path $PSScriptRoot 'sentinel.exe'
& $source version
if ($LASTEXITCODE -ne 0) { throw 'Sentinel failed its startup check.' }
New-Item -ItemType Directory -Path $destination -Force | Out-Null
Copy-Item -LiteralPath $source -Destination (Join-Path $destination 'sentinel.exe') -Force
$userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
if (($userPath -split ';') -notcontains $destination) {
    $entries = @($destination, $userPath) | Where-Object { $_ }
    [Environment]::SetEnvironmentVariable('Path', ($entries -join ';'), 'User')
}
Write-Output 'Installed. Close and reopen your terminal and run sentinel.'
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Output 'Install Git and add it to PATH for history or authenticated scans.'
}
