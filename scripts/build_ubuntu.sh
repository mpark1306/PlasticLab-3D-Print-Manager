#!/bin/bash
# Build script for Ubuntu 24.04

echo "Building PlasticLab for Ubuntu 24.04..."

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build dist

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Build with PyInstaller
echo "Building executable with PyInstaller..."
pyinstaller PlasticLab.spec

# Check if build was successful
if [ -f "dist/PlasticLab" ]; then
    echo "✓ Build successful!"
    echo "Executable location: dist/PlasticLab"
    echo ""
    echo "To install system-wide, run:"
    echo "  sudo cp dist/PlasticLab /usr/local/bin/"
    echo ""
    echo "Or run directly with:"
    echo "  ./dist/PlasticLab"
else
    echo "✗ Build failed!"
    exit 1
fi

# Deactivate virtual environment
deactivate
