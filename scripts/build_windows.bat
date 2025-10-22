@echo off
REM Build script for Windows

echo Building PlasticLab for Windows...

REM Clean previous builds
echo Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Build with PyInstaller
echo Building executable with PyInstaller...
pyinstaller PlasticLab.spec

REM Check if build was successful
if exist "dist\PlasticLab.exe" (
    echo.
    echo ✓ Build successful!
    echo Executable location: dist\PlasticLab.exe
    echo.
    echo You can now run the application by double-clicking:
    echo   dist\PlasticLab.exe
    echo.
    echo Or create a desktop shortcut to this file.
) else (
    echo ✗ Build failed!
    exit /b 1
)

REM Deactivate virtual environment
call deactivate
