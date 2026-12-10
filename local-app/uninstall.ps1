$dir = $PSScriptRoot
Write-Host "This removes the Y7 Report Generator from $dir,"
Write-Host 'its desktop and Start menu shortcuts, and the in-app Uninstall link.'
$a = Read-Host 'Uninstall now? (Y/N)'
if ($a -notmatch '^[Yy]') { exit }
Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path ([Environment]::GetFolderPath('Desktop')) 'Y7 Report Generator.lnk')
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue (Join-Path ([Environment]::GetFolderPath('Programs')) 'Y7 Report Generator')
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue 'HKCU:\Software\Classes\y7report-uninstall'
Write-Host 'Uninstalled. This window will close.'
# delete the app folder after this script has exited
Start-Process cmd -WorkingDirectory $env:TEMP -WindowStyle Hidden -ArgumentList "/c timeout /t 2 >nul & rd /s /q `"$dir`""
Start-Sleep 1
