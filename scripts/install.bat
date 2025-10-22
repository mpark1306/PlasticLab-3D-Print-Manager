@echo off
REM PlasticLab Installation Script for Windows
REM Run as Administrator

echo ====================================
echo PlasticLab v1.2.0 Installation
echo ====================================
echo.

REM Check for admin rights
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo Error: This script must be run as Administrator
    echo Right-click on install.bat and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

REM Installation directory
set INSTALL_DIR=C:\Program Files\PlasticLab
echo Installing to: %INSTALL_DIR%
echo.

REM Create installation directory
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"

REM Copy application files
echo Copying application files...
xcopy /E /I /Y plasticlab "%INSTALL_DIR%\plasticlab" >nul
copy /Y requirements.txt "%INSTALL_DIR%\" >nul

REM Copy icon if it exists
if exist "icon.png" (
    echo Installing application icon...
    copy /Y icon.png "%INSTALL_DIR%\" >nul
) else if exist "plasticlab.png" (
    echo Installing application icon...
    copy /Y plasticlab.png "%INSTALL_DIR%\icon.png" >nul
) else (
    echo Warning: No icon file found
)

REM Create virtual environment
echo Creating Python virtual environment...
python -m venv "%INSTALL_DIR%\venv"

REM Install dependencies
echo Installing Python dependencies...
"%INSTALL_DIR%\venv\Scripts\pip" install --upgrade pip >nul 2>&1
"%INSTALL_DIR%\venv\Scripts\pip" install -r "%INSTALL_DIR%\requirements.txt" >nul 2>&1

REM Create launcher batch file
echo Creating launcher script...
(
echo @echo off
echo REM PlasticLab Launcher
echo.
echo cd /d "%%~dp0"
echo call venv\Scripts\activate.bat
echo python -m plasticlab.main %%*
) > "%INSTALL_DIR%\plasticlab.bat"

REM Create desktop shortcut
echo Creating desktop shortcut...
set DESKTOP=%USERPROFILE%\Desktop
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP%\PlasticLab.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\plasticlab.bat'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Description = 'PlasticLab - 3D Print Manager'; if (Test-Path '%INSTALL_DIR%\icon.png') { $Shortcut.IconLocation = '%INSTALL_DIR%\icon.png' }; $Shortcut.Save()"

REM Add to PATH (optional)
echo.
echo Do you want to add PlasticLab to system PATH?
echo This will allow you to run 'plasticlab' from any command prompt.
set /p ADD_PATH="Add to PATH? (Y/N): "

if /I "%ADD_PATH%"=="Y" (
    setx /M PATH "%PATH%;%INSTALL_DIR%" >nul
    echo Added to system PATH
)

echo.
echo ====================================
echo Installation Complete!
echo ====================================
echo.
echo PlasticLab has been installed to:
echo %INSTALL_DIR%
echo.
echo You can now run PlasticLab:
echo.
echo 1. Double-click the desktop shortcut 'PlasticLab'
echo.
echo 2. Run from Start Menu search: 'PlasticLab'
echo.
if /I "%ADD_PATH%"=="Y" (
    echo 3. From command prompt: plasticlab
    echo    ^(restart command prompt for PATH to take effect^)
    echo.
)
echo Installation directory: %INSTALL_DIR%
echo.
pause
