@echo off
chcp 65001 >nul
title WeChat Multi-Launch Tool
color 0A

echo ========================================
echo      WeChat Multi-Launch Tool
echo ========================================
echo    Author: https://xoxome.online
echo ========================================
echo.

set "WECHAT=C:\Program Files\Tencent\Weixin\Weixin.exe"

if not exist "%WECHAT%" (
    echo [ERROR] WeChat not found
    echo Path: %WECHAT%
    echo.
    pause
    exit /b 1
)

echo [INFO] WeChat Path: %WECHAT%
echo.

set /p NUM="Enter number of instances to launch (1-10): "

if "%NUM%"=="" set NUM=3

echo.
echo [START] Launching %NUM% WeChat instances...
echo.

for /L %%i in (1,1,%NUM%) do (
    echo [%%i/%NUM%] Launching instance %%i...
    cmd /c start "" "%WECHAT%"
    timeout /t 2 /nobreak >nul
)

echo.
echo [WAIT] Waiting 3 seconds to check processes...
timeout /t 3 /nobreak >nul

for /f %%a in ('tasklist ^| find /c "Weixin.exe"') do set COUNT=%%a

echo.
echo ========================================
echo [RESULT] Running WeChat processes: %COUNT%
echo ========================================
echo.

if %COUNT% LSS %NUM% (
    echo [WARNING] Fewer instances than expected!
    echo.
    echo Your WeChat version has single-instance protection.
    echo.
    echo Solutions:
    echo   1. Use WeChat Enterprise Edition
    echo   2. Use Virtual Machines
    echo   3. Use Sandbox software
    echo   4. Use advanced DLL injection tools
    echo.
) else (
    echo [SUCCESS] All instances launched!
    echo.
)

pause

