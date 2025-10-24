@echo off
chcp 65001 >nul
title WXWork Multi-Launch Tool
color 0A

echo ========================================
echo   WXWork Multi-Launch Tool
echo ========================================
echo    Author: https://xoxome.online
echo ========================================
echo.

if not exist "C:\Program Files (x86)\WXWork\WXWork.exe" (
    echo [ERROR] WXWork not found
    echo Path: C:\Program Files ^(x86^)\WXWork\WXWork.exe
    echo.
    pause
    exit /b 1
)

echo [INFO] WXWork Path: C:\Program Files ^(x86^)\WXWork\WXWork.exe
echo.

set /p NUM="Enter number of instances to launch (1-10): "

if "%NUM%"=="" set NUM=2

echo.
echo [START] Launching %NUM% WXWork instances...
echo.

for /L %%i in (1,1,%NUM%) do (
    echo [%%i/%NUM%] Launching instance %%i...
    cmd /c start "" "C:\Program Files (x86)\WXWork\WXWork.exe"
    timeout /t 5 /nobreak >nul
)

echo.
echo [WAIT] Waiting 3 seconds to check processes...
timeout /t 3 /nobreak >nul

for /f %%a in ('tasklist ^| find /c "WXWork.exe"') do set COUNT=%%a

echo.
echo ========================================
echo [RESULT] Running WXWork processes: %COUNT%
echo ========================================
echo.

if %COUNT% LSS %NUM% (
    echo [WARNING] Fewer instances than expected!
    echo.
    echo WXWork has single-instance protection.
    echo.
) else (
    echo [SUCCESS] All instances launched!
    echo.
)

pause
