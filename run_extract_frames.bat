@echo off
chcp 65001 >nul
title AI Video First/Last Frame Extractor (@rillvela)

echo ============================================================
echo  AI Video First/Last Frame Extractor  ^|  AI動画 先頭・最終フレーム抽出
echo  by @rillvela  ^|  https://rillvela.booth.pm/  ^|  https://rillvela.gumroad.com/
echo ============================================================
echo.

rem Prefer "python", fall back to the Windows "py" launcher.
set "PY=python"
where python >nul 2>nul || set "PY=py"

rem Drag-and-drop: a video file or folder dropped onto this .bat is processed directly.
if not "%~1"=="" (
    echo [Drag ^& drop detected] %~1
    %PY% "%~dp0extract_first_last_frame.py" "%~1"
    echo.
    pause
    exit /b %ERRORLEVEL%
)

:MENU
echo [1] Extract first/last frames from a folder (PNG)
echo [2] Extract first/last frames from a folder (JPG)
echo [3] Check environment (Python / ffmpeg)
echo [4] Run demo self-test
echo [0] Exit
echo.
set "CHOICE="
set /p CHOICE=Choose (0-4): 

if "%CHOICE%"=="1" goto RUN_PNG
if "%CHOICE%"=="2" goto RUN_JPG
if "%CHOICE%"=="3" goto CHECK_ENV
if "%CHOICE%"=="4" goto RUN_DEMO
if "%CHOICE%"=="0" exit /b 0
echo Invalid choice.
goto MENU

:RUN_PNG
set "TARGET="
set /p TARGET=Paste a video folder path (or drag ^& drop it here) and press Enter: 
set TARGET=%TARGET:"=%
%PY% "%~dp0extract_first_last_frame.py" "%TARGET%" --format png
echo.
pause
goto MENU

:RUN_JPG
set "TARGET="
set /p TARGET=Paste a video folder path (or drag ^& drop it here) and press Enter: 
set TARGET=%TARGET:"=%
%PY% "%~dp0extract_first_last_frame.py" "%TARGET%" --format jpg
echo.
pause
goto MENU

:CHECK_ENV
%PY% "%~dp0extract_first_last_frame.py" --check
echo.
pause
goto MENU

:RUN_DEMO
%PY% "%~dp0extract_first_last_frame.py" --demo
echo.
pause
goto MENU
