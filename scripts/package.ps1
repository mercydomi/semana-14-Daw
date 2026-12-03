$ErrorActionPreference='Stop'
$root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$zip=Join-Path $root 'Semana14_Microservicios_Auth_Catalog.zip'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
if (Test-Path -LiteralPath $zip) { Remove-Item -LiteralPath $zip }
$archive=[System.IO.Compression.ZipFile]::Open($zip,[System.IO.Compression.ZipArchiveMode]::Create)
try {
 Get-ChildItem -LiteralPath $root -File -Recurse -Force | Where-Object {
  $relative=$_.FullName.Substring($root.Length+1)
  $relative -notmatch '(^|[\\/])(\.venv|__pycache__|\.git|\.codex|\.agents)([\\/]|$)' -and
  $_.Name -notin @('.env','Semana14_Microservicios_Auth_Catalog.zip') -and
  $_.Extension -notin @('.pyc','.sqlite3','.log','.tmp')
 } | ForEach-Object {
  $relative=$_.FullName.Substring($root.Length+1).Replace('\','/')
  [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($archive,$_.FullName,$relative) | Out-Null
 }
} finally { $archive.Dispose() }
Write-Output "ZIP creado: $zip"
