@echo off
setlocal
title Install Y7 Report Generator
set "SRC=%~dp0"
set "DEST=D:\Y7 Report Generator"
if not exist D:\ (
  echo Drive D: was not found, so the app will go in your user folder instead.
  set "DEST=%LOCALAPPDATA%\Y7 Report Generator"
)
echo Installing to "%DEST%" ...
if not exist "%DEST%" mkdir "%DEST%"
copy /y "%SRC%Y7 Report Generator.html" "%DEST%\" >nul
copy /y "%SRC%Uninstall.bat" "%DEST%\" >nul
copy /y "%SRC%README.txt" "%DEST%\" >nul

rem Uninstall button inside the app: register the y7report-uninstall: link for this user only (no admin needed)
reg add "HKCU\Software\Classes\y7report-uninstall" /ve /d "URL:Y7 Report Generator uninstall" /f >nul
reg add "HKCU\Software\Classes\y7report-uninstall" /v "URL Protocol" /d "" /f >nul
reg add "HKCU\Software\Classes\y7report-uninstall\shell\open\command" /ve /d "\"%DEST%\Uninstall.bat\"" /f >nul

rem Shortcuts: open as its own window (Edge, else Chrome, else default browser)
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
 "$d=$env:DEST; $page=$d+'\Y7 Report Generator.html'; $url='file:///'+($page -replace '\\','/' -replace ' ','%%20');" ^
 "$b=@(\"${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe\",\"$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe\",\"$env:ProgramFiles\Google\Chrome\Application\chrome.exe\",\"$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe\") | Where-Object {Test-Path $_} | Select-Object -First 1;" ^
 "$ws=New-Object -ComObject WScript.Shell; $sm=[Environment]::GetFolderPath('Programs')+'\Y7 Report Generator'; New-Item -ItemType Directory -Force $sm | Out-Null;" ^
 "foreach($lnk in @([Environment]::GetFolderPath('Desktop')+'\Y7 Report Generator.lnk',$sm+'\Y7 Report Generator.lnk')){ $s=$ws.CreateShortcut($lnk); if($b){$s.TargetPath=$b; $s.Arguments='--app='+$url; $s.IconLocation=$b+',0'} else {$s.TargetPath=$page}; $s.WorkingDirectory=$d; $s.Save() };" ^
 "$u=$ws.CreateShortcut($sm+'\Uninstall Y7 Report Generator.lnk'); $u.TargetPath=$d+'\Uninstall.bat'; $u.WorkingDirectory=$d; $u.Save()"

echo.
echo Done. Open "Y7 Report Generator" from your desktop or Start menu.
echo To remove it: the Uninstall button in the app, or Start menu ^> Y7 Report Generator ^> Uninstall.
start "" "%USERPROFILE%\Desktop\Y7 Report Generator.lnk"
pause
