#!/bin/bash
# PlasticLab Installation Script for Ubuntu/Linux

echo "================================"
echo "PlasticLab v1.2.0 Installation"
echo "================================"
echo ""

# Check if running as root
if [ "$EUID" -ne 0 ]; then 
    echo "Please run with sudo:"
    echo "  sudo ./install.sh"
    exit 1
fi

# Get the actual user (not root)
ACTUAL_USER=${SUDO_USER:-$USER}
ACTUAL_HOME=$(eval echo ~$ACTUAL_USER)

echo "Installing PlasticLab for user: $ACTUAL_USER"
echo ""

# Install directory
INSTALL_DIR="/opt/plasticlab"
echo "Creating installation directory: $INSTALL_DIR"
mkdir -p "$INSTALL_DIR"

# Copy application files
echo "Copying application files..."
cp -r plasticlab "$INSTALL_DIR/"
cp requirements.txt "$INSTALL_DIR/"
cp scripts/plasticlab.desktop "$INSTALL_DIR/"

# Copy icon if it exists
if [ -f "icon.png" ]; then
    echo "Installing application icon..."
    cp icon.png "$INSTALL_DIR/"
elif [ -f "plasticlab.png" ]; then
    echo "Installing application icon..."
    cp plasticlab.png "$INSTALL_DIR/icon.png"
else
    echo "Warning: No icon file found (icon.png or plasticlab.png)"
    echo "You can add it later to $INSTALL_DIR/icon.png"
fi

# Create virtual environment
echo "Creating Python virtual environment..."
python3 -m venv "$INSTALL_DIR/venv"

# Install dependencies
echo "Installing Python dependencies..."
"$INSTALL_DIR/venv/bin/pip" install --upgrade pip > /dev/null 2>&1
"$INSTALL_DIR/venv/bin/pip" install -r "$INSTALL_DIR/requirements.txt" > /dev/null 2>&1

# Create launcher script
echo "Creating launcher script..."
cat > "$INSTALL_DIR/run.sh" << 'EOF'
#!/bin/bash
# PlasticLab Launcher Script

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Activate virtual environment and run the application
cd "$SCRIPT_DIR"
source "$SCRIPT_DIR/venv/bin/activate"
python -m plasticlab.main "$@"
EOF

chmod +x "$INSTALL_DIR/run.sh"

# Create desktop entry
echo "Creating desktop menu entry..."
cp "$INSTALL_DIR/plasticlab.desktop" /usr/share/applications/

# Create symbolic link
echo "Creating system-wide command..."
ln -sf "$INSTALL_DIR/run.sh" /usr/local/bin/plasticlab

# Set permissions
echo "Setting permissions..."
ACTUAL_GROUP=$(id -gn $ACTUAL_USER)
chown -R $ACTUAL_USER:"$ACTUAL_GROUP" "$INSTALL_DIR"
chmod -R 755 "$INSTALL_DIR"

echo ""
echo "================================"
echo "Installation Complete!"
echo "================================"
echo ""
echo "You can now run PlasticLab in the following ways:"
echo ""
echo "1. From the application menu:"
echo "   Look for 'PlasticLab' in your applications"
echo ""
echo "2. From the terminal:"
echo "   plasticlab"
echo ""
echo "3. Direct execution:"
echo "   /opt/plasticlab/plasticlab"
echo ""
echo "Installation location: $INSTALL_DIR"
echo ""
echo "To uninstall, run: sudo ./uninstall.sh"
echo ""
