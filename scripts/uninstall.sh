#!/bin/bash
# PlasticLab Uninstallation Script

echo "===================================="
echo "PlasticLab v1.2.0 Uninstallation"
echo "===================================="
echo ""

# Check if running as root
if [ "$EUID" -ne 0 ]; then 
    echo "Please run with sudo:"
    echo "  sudo ./uninstall.sh"
    exit 1
fi

# Confirm uninstallation
read -p "Are you sure you want to uninstall PlasticLab? (y/N) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Uninstallation cancelled."
    exit 0
fi

echo ""
echo "Uninstalling PlasticLab..."

# Remove application directory
if [ -d "/opt/plasticlab" ]; then
    echo "Removing application files..."
    rm -rf /opt/plasticlab
fi

# Remove desktop entry
if [ -f "/usr/share/applications/plasticlab.desktop" ]; then
    echo "Removing desktop menu entry..."
    rm /usr/share/applications/plasticlab.desktop
fi

# Remove symbolic link
if [ -L "/usr/local/bin/plasticlab" ]; then
    echo "Removing system command..."
    rm /usr/local/bin/plasticlab
fi

# Update desktop database
if command -v update-desktop-database &> /dev/null; then
    echo "Updating desktop database..."
    update-desktop-database /usr/share/applications/ 2>/dev/null
fi

echo ""
echo "===================================="
echo "Uninstallation Complete!"
echo "===================================="
echo ""
echo "PlasticLab has been removed from your system."
echo ""
echo "Note: Your database and STL files in your home directory"
echo "      (if any) were not deleted. You can remove them manually:"
echo "      ~/plasticlab.db"
echo "      ~/stl_files/"
echo ""
