@echo off
REM PlasticLab Uninstallation Script for Windows
REM Run as Administrator

echo ======================================
echo PlasticLab v1.2.0 Uninstallation
echo ======================================
echo.

REM Check for admin rights
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo Error: This script must be run as Administrator
    echo Right-click on uninstall.bat and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

set INSTALL_DIR=C:\Program Files\PlasticLab
set DESKTOP=%USERPROFILE%\Desktop

echo This will remove PlasticLab from your system.
set /p CONFIRM="Are you sure? (Y/N): "

if /I not "%CONFIRM%"=="Y" (
    echo Uninstallation cancelled.
    pause
    exit /b 0
)

echo.
echo Uninstalling PlasticLab...

REM Remove desktop shortcut
if exist "%DESKTOP%\PlasticLab.lnk" (
    echo Removing desktop shortcut...
    del "%DESKTOP%\PlasticLab.lnk"
)

REM Remove installation directory
if exist "%INSTALL_DIR%" (
    echo Removing application files...
    rmdir /S /Q "%INSTALL_DIR%"
)

echo.
echo ======================================
echo Uninstallation Complete!
echo ======================================
echo.
echo PlasticLab has been removed from your system.
echo.
echo Note: Your database and STL files were not deleted.
echo You can remove them manually if needed:
echo   %USERPROFILE%\plasticlab.db
echo   %USERPROFILE%\stl_files\
echo.
pause
