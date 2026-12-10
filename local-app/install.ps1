$ErrorActionPreference = 'Stop'
$src  = $PSScriptRoot
$dest = 'D:\Y7 Report Generator'
if (-not (Test-Path 'D:\')) { $dest = Join-Path $env:LOCALAPPDATA 'Y7 Report Generator'; Write-Host 'No D: drive found, installing in your user folder.' }
Write-Host "Installing to $dest ..."
New-Item -ItemType Directory -Force -Path $dest | Out-Null
foreach ($f in 'Y7 Report Generator.html','Uninstall.bat','uninstall.ps1','README.txt') { Copy-Item -Force (Join-Path $src $f) $dest }

# In-app Uninstall button: register the y7report-uninstall: link for this user only
$key = 'HKCU:\Software\Classes\y7report-uninstall'
New-Item -Force -Path "$key\shell\open\command" | Out-Null
Set-Item -Path $key -Value 'URL:Y7 Report Generator uninstall'
New-ItemProperty -Force -Path $key -Name 'URL Protocol' -Value '' | Out-Null
Set-Item -Path "$key\shell\open\command" -Value ('"' + (Join-Path $dest 'Uninstall.bat') + '"')

# Shortcuts open the app in its own window (Edge, else Chrome, else default browser)
$page = Join-Path $dest 'Y7 Report Generator.html'
$url  = ([System.Uri]$page).AbsoluteUri
$browser = @(
  (Join-Path ${env:ProgramFiles(x86)} 'Microsoft\Edge\Application\msedge.exe'),
  (Join-Path $env:ProgramFiles 'Microsoft\Edge\Application\msedge.exe'),
  (Join-Path $env:ProgramFiles 'Google\Chrome\Application\chrome.exe'),
  (Join-Path $env:LOCALAPPDATA 'Google\Chrome\Application\chrome.exe')
) | Where-Object { Test-Path $_ } | Select-Object -First 1

$ws = New-Object -ComObject WScript.Shell
$desktop = [Environment]::GetFolderPath('Desktop')
$menu = Join-Path ([Environment]::GetFolderPath('Programs')) 'Y7 Report Generator'
New-Item -ItemType Directory -Force -Path $menu | Out-Null
$appLinks = @((Join-Path $desktop 'Y7 Report Generator.lnk'), (Join-Path $menu 'Y7 Report Generator.lnk'))
foreach ($lnk in $appLinks) {
  $s = $ws.CreateShortcut($lnk)
  if ($browser) { $s.TargetPath = $browser; $s.Arguments = "--app=`"$url`""; $s.IconLocation = "$browser,0" } else { $s.TargetPath = $page }
  $s.WorkingDirectory = $dest; $s.Save()
}
$u = $ws.CreateShortcut((Join-Path $menu 'Uninstall Y7 Report Generator.lnk'))
$u.TargetPath = Join-Path $dest 'Uninstall.bat'; $u.WorkingDirectory = $dest; $u.Save()

Write-Host ''
Write-Host 'Done. Open "Y7 Report Generator" from your desktop or Start menu.'
Write-Host 'To remove it: the Uninstall button in the app, or Start menu > Y7 Report Generator > Uninstall.'
Invoke-Item $appLinks[0]
