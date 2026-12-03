@echo off
setlocal
set "PROJECT=%~dp0"
set "PYTHON=%PROJECT%.venv\Scripts\python.exe"
set "TASK=Greed Roster Bot"
title Greed Roster Bot - Stop All Instances

fltmc >nul 2>&1
if errorlevel 1 (
    echo Requesting Administrator privileges...
    powershell.exe -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

echo Disabling and stopping scheduled task...
schtasks /Change /TN "%TASK%" /Disable >nul 2>&1
schtasks /End /TN "%TASK%" >nul 2>&1

echo Stopping bot processes associated with this project...
powershell.exe -NoProfile -Command "$p='%PYTHON%'; $dir='%PROJECT%'; Get-CimInstance Win32_Process | Where-Object { ($_.Name -in @('python.exe','pythonw.exe')) -and $_.CommandLine -match '(?i)(^|\s|\x22)bot\.py(\s|\x22|$)' -and (($_.ExecutablePath -ieq $p) -or ($_.CommandLine.IndexOf($dir,[StringComparison]::OrdinalIgnoreCase) -ge 0)) } | ForEach-Object { Write-Host ('Stopping PID '+$_.ProcessId); Stop-Process -Id $_.ProcessId -Force -ErrorAction Continue }"

echo.
echo Finished. Scheduled task remains disabled until maintenance mode restarts it.
pause
