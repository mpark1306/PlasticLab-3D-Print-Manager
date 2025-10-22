# PlasticLab Installation Guide

## System Installation (Recommended)

Install PlasticLab system-wide for easy access from anywhere.

### Ubuntu/Linux Installation

#### Prerequisites
- Python 3.8 or higher
- sudo/root access
- Internet connection (for dependencies)

#### Steps

1. **Navigate to PlasticLab directory:**
   ```bash
   cd PlasticLab
   ```

2. **Add icon (if you have one):**
   ```bash
   # Place your icon file as icon.png or plasticlab.png in the directory
   cp /path/to/your/icon.png icon.png
   ```

3. **Make installation script executable:**
   ```bash
   chmod +x install.sh
   ```

4. **Run installation:**
   ```bash
   sudo ./install.sh
   ```

5. **Done!** PlasticLab is now installed.

#### Usage After Installation

**From Application Menu:**
- Press Super/Windows key
- Type "PlasticLab"
- Click the icon

**From Terminal:**
```bash
plasticlab
```

**From Anywhere:**
```bash
/opt/plasticlab/plasticlab
```

#### Uninstallation

```bash
sudo ./uninstall.sh
```

---

### Windows Installation

#### Prerequisites
- Python 3.8 or higher installed
- Administrator access
- Internet connection (for dependencies)

#### Steps

1. **Navigate to PlasticLab folder**

2. **Add icon (optional):**
   - Place your icon file as `icon.png` or `plasticlab.png` in the folder

3. **Right-click on `install.bat`**

4. **Select "Run as administrator"**

5. **Follow the prompts:**
   - Choose whether to add to system PATH
   - Wait for installation to complete

6. **Done!** PlasticLab is installed.

#### Usage After Installation

**Desktop Shortcut:**
- Double-click the "PlasticLab" shortcut on your desktop

**Start Menu:**
- Press Windows key
- Type "PlasticLab"
- Press Enter

**Command Prompt (if added to PATH):**
```cmd
plasticlab
```

#### Uninstallation

1. Right-click on `uninstall.bat`
2. Select "Run as administrator"
3. Confirm when prompted

---

## Portable Installation (Development)

Run PlasticLab without system installation.

### Quick Run (Any Platform)

**Linux/Ubuntu:**
```bash
./run.sh
```

**Windows:**
```cmd
run.bat
```

This creates a local virtual environment and runs the app.

---

## Installation Locations

### Ubuntu/Linux
- **Application Files:** `/opt/plasticlab/`
- **Desktop Entry:** `/usr/share/applications/plasticlab.desktop`
- **Command Symlink:** `/usr/local/bin/plasticlab`
- **Icon:** `/opt/plasticlab/icon.png`
- **User Data:** `~/plasticlab.db` and `~/stl_files/`

### Windows
- **Application Files:** `C:\Program Files\PlasticLab\`
- **Desktop Shortcut:** `%USERPROFILE%\Desktop\PlasticLab.lnk`
- **User Data:** `%USERPROFILE%\plasticlab.db` and `%USERPROFILE%\stl_files\`

---

## Icon Setup

### Preparing Your Icon

**Recommended Specifications:**
- Format: PNG (with transparency)
- Size: 256x256 pixels or 512x512 pixels
- Aspect Ratio: 1:1 (square)
- Content: 3D printer, printer icon, or "PL" logo

**File Naming:**
- Name it `icon.png` or `plasticlab.png`
- Place it in the PlasticLab directory before installation

### Without an Icon

The application will still install and work perfectly without an icon. You can:
- Add the icon later to the installation directory
- Use the default system icon

---

## Post-Installation

### First Run
1. Launch PlasticLab
2. Application creates database automatically
3. Start adding your 3D print projects!

### Data Location
Your data is stored locally:
- Database: `plasticlab.db` (in your home directory)
- STL Files: `stl_files/` folder (in your home directory)

### Backup Your Data
Important files to backup:
```bash
# Linux
~/plasticlab.db
~/stl_files/

# Windows
%USERPROFILE%\plasticlab.db
%USERPROFILE%\stl_files\
```

---

## Troubleshooting Installation

### Linux Issues

**"Permission denied"**
```bash
chmod +x install.sh
sudo ./install.sh
```

**"Python not found"**
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

**Desktop entry not showing**
```bash
update-desktop-database /usr/share/applications/
```

### Windows Issues

**"Python is not recognized"**
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation

**"Access denied"**
- Right-click `install.bat`
- Select "Run as administrator"

**Missing DLL errors**
- Install Visual C++ Redistributable
- Available from Microsoft website

---

## Updating PlasticLab

### Method 1: Reinstall
1. Uninstall current version
2. Install new version
3. Your data remains intact

### Method 2: Manual Update
1. Navigate to installation directory
2. Replace application files
3. Reinstall dependencies if needed

---

## Distribution

### Creating a Release Package

**For Linux:**
```bash
# Create tarball
tar -czf plasticlab-1.2.0-linux.tar.gz \
    plasticlab/ \
    requirements.txt \
    plasticlab.desktop \
    install.sh \
    uninstall.sh \
    README.md \
    icon.png
```

**For Windows:**
```cmd
REM Create ZIP archive
REM Include: plasticlab/, requirements.txt, install.bat, 
REM          uninstall.bat, README.md, icon.png
```

### Sharing Your Installation

Users will need:
1. The PlasticLab package (ZIP/tarball)
2. Python 3.8+ installed
3. Run the appropriate install script

---

## Advanced Options

### Custom Installation Location (Linux)

Edit `install.sh` and change:
```bash
INSTALL_DIR="/opt/plasticlab"  # Change this
```

### Custom Installation Location (Windows)

Edit `install.bat` and change:
```batch
set INSTALL_DIR=C:\Program Files\PlasticLab  REM Change this
```

### Create Desktop Icon Only (Linux)

```bash
cp plasticlab.desktop ~/.local/share/applications/
# Edit the Exec and Icon paths in the file
```

---

## Next Steps

After installation:
1. ✅ Launch PlasticLab
2. ✅ Read the [Quick Start Guide](QUICKSTART.md)
3. ✅ Check out [User Manual](README.md)
4. ✅ Start managing your 3D prints!

---

**Installation Support:**
- Check README.md for general usage
- See TROUBLESHOOTING.md for common issues
- Open an issue on GitHub for help
