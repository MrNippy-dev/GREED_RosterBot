@echo off
title GREED Discord Bot
cd /d "%~dp0"

echo ========================================
echo          GREED DISCORD BOT
echo ========================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py -3"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo ERROR: Python was not found.
        echo Install Python 3 from https://www.python.org/downloads/
        echo Make sure to enable "Add Python to PATH".
        echo.
        pause
        exit /b 1
    )
    set "PYTHON=python"
)

if not exist "bot.py" (
    echo ERROR: bot.py was not found in this folder.
    echo Put this BAT file in the same folder as bot.py.
    echo.
    pause
    exit /b 1
)

if not exist ".env" (
    echo ERROR: .env was not found.
    echo Create your .env file with DISCORD_TOKEN, GUILD_ID and ROSTER_CHANNEL_ID.
    echo.
    pause
    exit /b 1
)

if not exist "config.json" (
    echo ERROR: config.json was not found.
    echo Put config.json in the same folder as bot.py.
    echo.
    pause
    exit /b 1
)

if not exist "raid_manager.py" (
    echo ERROR: raid_manager.py was not found.
    echo This bot imports raid_manager.py, so it must be in this folder.
    echo.
    pause
    exit /b 1
)

echo Starting GREED Discord Bot...
echo Press Ctrl+C to stop it.
echo.
%PYTHON% bot.py

echo.
echo ========================================
echo The bot has stopped.
echo Check the messages above for errors.
echo ========================================
pause
