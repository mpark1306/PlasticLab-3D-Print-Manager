# PlasticLab Project Structure

```
PlasticLab/
├── plasticlab/              # Main application package
│   ├── __init__.py         # Package initialization (version info)
│   ├── main.py             # GUI application and main window
│   └── database.py         # Database layer and operations
│
├── docs/                    # Documentation files
│   ├── INSTALLATION.md     # Installation instructions
│   ├── QUICKSTART.md       # Quick start guide
│   ├── DEVELOPMENT.md      # Development guide
│   ├── CHANGELOG.md        # Version history
│   ├── ICON_GUIDE.md       # Icon specifications
│   ├── DARK_THEME_UPDATE.md       # Dark theme documentation
│   ├── MODERNIZATION_UPDATE.md    # UI modernization notes
│   ├── PROJECT_OVERVIEW.txt       # Project overview
│   ├── PROJECT_SUMMARY.txt        # Project summary
│   ├── QUICK_REFERENCE.txt        # Quick reference
│   ├── VISUAL_COMPARISON.txt      # Visual comparison
│   └── GUI_MOCKUP.txt      # GUI mockup notes
│
├── scripts/                 # Installation and build scripts
│   ├── install.sh          # Linux installation script
│   ├── install.bat         # Windows installation script
│   ├── uninstall.sh        # Linux uninstallation script
│   ├── uninstall.bat       # Windows uninstallation script
│   ├── build_ubuntu.sh     # Ubuntu build script
│   ├── build_windows.bat   # Windows build script
│   ├── setup.py            # Python package setup
│   ├── PlasticLab.spec     # PyInstaller spec file
│   └── plasticlab.desktop  # Linux desktop entry file
│
├── README.md                # Main project documentation
├── LICENSE                  # Software license
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
├── icon.png                # Application icon
├── run.sh                  # Quick run script (Linux)
└── run.bat                 # Quick run script (Windows)
```

## Key Directories

### `plasticlab/`
Contains the main Python application code. This is the package that gets installed.

### `docs/`
All documentation files organized in one place.

### `scripts/`
Installation, uninstallation, and build scripts for both Linux and Windows platforms.

## Running the Application

### Development Mode
```bash
# Linux/macOS
./run.sh

# Windows
run.bat
```

### Installed Mode
```bash
# Linux (after running scripts/install.sh)
plasticlab

# Windows (after running scripts/install.bat)
PlasticLab  # from Start Menu
```

## Installation

For detailed installation instructions, see [docs/INSTALLATION.md](docs/INSTALLATION.md).

### Quick Install

**Linux:**
```bash
cd scripts
sudo ./install.sh
```

**Windows:**
```cmd
cd scripts
install.bat
```
(Run as Administrator)

## Data Storage

When installed, PlasticLab stores user data in:
- **Linux/macOS:** `~/.plasticlab/`
  - Database: `~/.plasticlab/plasticlab.db`
  - STL files: `~/.plasticlab/stl_files/`
- **Windows:** `%USERPROFILE%\.plasticlab\`
  - Database: `%USERPROFILE%\.plasticlab\plasticlab.db`
  - STL files: `%USERPROFILE%\.plasticlab\stl_files\`
