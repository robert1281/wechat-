@echo off
title WXWork with Sandboxie
color 0B

echo ========================================
echo  WXWork Multi-Launch with Sandboxie
echo ========================================
echo    Author: https://xoxome.online
echo ========================================
echo.

set SANDBOXIE=C:\Program Files\Sandboxie-Plus\Start.exe
set WXWORK=C:\Program Files (x86)\WXWork\WXWork.exe

echo [Step 1] Checking Sandboxie...
if not exist "%SANDBOXIE%" (
    echo [ERROR] Sandboxie-Plus not found!
    echo.
    echo Please download from:
    echo https://github.com/sandboxie-plus/Sandboxie/releases/latest
    echo.
    pause
    exit /b 1
)

echo [OK] Sandboxie found: %SANDBOXIE%
echo.

echo [Step 2] Checking WXWork...
if not exist "%WXWORK%" (
    echo [ERROR] WXWork not found!
    pause
    exit /b 1
)

echo [OK] WXWork found: %WXWORK%
echo.

set /p NUM="Enter number of instances (1-10): "
if "%NUM%"=="" set NUM=2

echo.
echo [Step 3] Launching %NUM% WXWork instances in Sandboxie...
echo.

for /L %%i in (1,1,%NUM%) do (
    echo   [%%i/%NUM%] Starting WXWork in sandbox AppBox_%%i...
    "%SANDBOXIE%" /box:AppBox_%%i "%WXWORK%"
    timeout /t 3 /nobreak >nul
)

echo.
echo ========================================
echo SUCCESS!
echo ========================================
echo.
echo %NUM% WXWork instances launched in separate sandboxes.
echo Each instance runs independently with its own data.
echo.
echo You can manage sandboxes in Sandboxie Control Panel.
echo.
pause

