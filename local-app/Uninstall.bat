@echo off
title Uninstall Y7 Report Generator
set "APPDIR=%~dp0"
if "%APPDIR:~-1%"=="\" set "APPDIR=%APPDIR:~0,-1%"
echo This removes the Y7 Report Generator from "%APPDIR%",
echo its desktop and Start menu shortcuts, and the in-app Uninstall link.
choice /c YN /m "Uninstall now"
if errorlevel 2 exit /b
powershell -NoProfile -Command "Remove-Item -Force -ErrorAction SilentlyContinue ([Environment]::GetFolderPath('Desktop')+'\Y7 Report Generator.lnk'); Remove-Item -Recurse -Force -ErrorAction SilentlyContinue ([Environment]::GetFolderPath('Programs')+'\Y7 Report Generator')"
reg delete "HKCU\Software\Classes\y7report-uninstall" /f >nul 2>&1
echo Uninstalled. This window will close.
cd /d "%TEMP%"
timeout /t 2 >nul
(goto) 2>nul & rd /s /q "%APPDIR%"
