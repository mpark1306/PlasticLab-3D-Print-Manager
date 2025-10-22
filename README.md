# PlasticLab 🎨🖨️

> Your friendly 3D print manager - because keeping track of 47 STL files named "final_FINAL_v3_really_final.stl" shouldn't be this hard!

A simple, clean desktop app that helps you organize your 3D printing projects. Whether you're printing practical parts or questionable decorations, PlasticLab keeps everything in one place.

![PlasticLab](https://img.shields.io/badge/Python-3.8%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Ubuntu%20%7C%20Windows-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## What It Does

- **Organize Your Projects** - Keep all your print ideas, files, and notes in one spot
- **Store Files or Links** - Upload STL files directly or save links from Thingiverse, Printables, etc.
- **Click to Open** - Just click on any file or link in the table to open it instantly
- **Take Notes** - Jot down print settings, modifications, or "why did I want to print this?"
- **Set Priorities** - Mark what needs to print first (spoiler: everything is high priority)
- **Track Status** - Know what's printing, what's done, and what's still in the queue
- **Count Copies** - Need 4 of these? Just set the quantity
- **Dark Theme** - Easy on the eyes during those late-night print sessions
- **Works Everywhere** - Ubuntu, Windows, wherever you need it

## Why PlasticLab?

Because you're tired of:
- Forgetting where you saved that cool STL
- Not remembering which settings worked last time
- Losing track of what still needs printing
- Scrolling through endless browser bookmarks

## Getting Started

### Easy Install

**Linux/Ubuntu:**
```bash
cd scripts
sudo ./install.sh
```
Then look for "PlasticLab" in your apps menu or just type `plasticlab` in a terminal.

**Windows:**
Right-click `scripts/install.bat` and "Run as Administrator", then find PlasticLab in your Start Menu.

> 📁 Want to know what goes where? Check out [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

### Ubuntu 24.04 - Manual Options

#### Option 1: Run from Source

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd PlasticLab
   ```

2. **Install Python dependencies** (Python 3.8+ required):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python -m plasticlab.main
   ```
   
   Or use the quick run script:
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

#### Option 2: Build Standalone Executable

1. **Run the build script**:
   ```bash
   cd scripts
   chmod +x build_ubuntu.sh
   ./build_ubuntu.sh
   ```

2. **Run the executable**:
   ```bash
   ./dist/PlasticLab
   ```

### Windows

#### Option 1: Run from Source

1. **Clone the repository** or download and extract the ZIP

2. **Install Python** (3.8 or higher) from [python.org](https://www.python.org/downloads/)

3. **Open Command Prompt** in the PlasticLab directory

4. **Install dependencies**:
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

5. **Run the application**:
   ```cmd
   python -m plasticlab.main
   ```
   
   Or use the quick run script:
   ```cmd
   run.bat
   ```

#### Option 2: Build Standalone Executable

1. **Run the build script**:
   ```cmd
   build_windows.bat
   ```

2. **Run the executable**:
   - Navigate to the `dist` folder
   - Double-click `PlasticLab.exe`

3. **Optional - Create Desktop Shortcut**:
   - Right-click on `PlasticLab.exe`
   - Select "Create shortcut"
   - Move the shortcut to your desktop

## How to Use It

### Adding a Print

1. Hit that "Add Print" button
2. Fill in what you want:
   - **Name** - What are you printing? (this is the only required field)
   - **Purpose** - Why do you need it?
   - **Quantity** - How many?
   - **Priority** - How urgent is it?
3. Add your STL:
   - Upload a file from your computer, OR
   - Paste a link from Thingiverse/Printables/wherever
   - (You can even do both!)
4. Jot down any notes about settings, colors, whatever
5. Click Save

### Opening Files & Links

Just click on anything in the STL column:
- **Local files** → Opens your file manager
- **Web links** → Opens in your browser

Simple as that!

### Editing or Deleting

- **Edit**: Double-click any row (or select it and click Edit)
- **Delete**: Select a row and click Delete

### Filtering

Use the dropdown at the top to filter by status - super handy when you just want to see what's left to print.
- Cancelled

### Understanding the Table

- **ID**: Unique identifier for each project
- **Name**: Project name (bold text)
- **Purpose**: What the print is for
- **Quantity**: Number of copies needed (centered)
- **Priority**: Color-coded (🔴 Red = High, 🔵 Blue = Normal, ⚫ Gray = Low)
- **Status**: Color-coded (🟢 Green = Completed, 🔵 Blue = Printing, 🟡 Orange = On Hold)
- **STL**: **Clickable!** Shows "📁 Open File" or "🔗 Open Link" - Click to open!
- **Notes Preview**: First 50 characters of notes

### Opening STL Files/Links *(NEW!)*

Simply **click** on the STL column in any row:
- **📁 Open File**: Opens your file manager with the STL file location
- **🔗 Open Link**: Opens the URL in your default web browser
- **📁 File | 🔗 Link**: Shows a dialog to choose which to open

This is the fastest way to access your files or source links!

## File Storage

- **Database**: `plasticlab.db` (created in the application directory)
- **STL Files**: Stored in `stl_files/` directory
- **Naming**: Files are automatically renamed with the project ID to avoid conflicts

## Development

### Project Structure

```
PlasticLab/
├── plasticlab/
│   ├── __init__.py         # Package initialization
│   ├── main.py             # Main GUI application
│   └── database.py         # Database models and operations
├── setup.py                # Python package setup
├── requirements.txt        # Python dependencies
├── PlasticLab.spec         # PyInstaller specification
├── build_ubuntu.sh         # Build script for Ubuntu
├── build_windows.bat       # Build script for Windows
├── run.sh                  # Quick run script (Ubuntu)
├── run.bat                 # Quick run script (Windows)
└── README.md               # This file
```

### Technologies Used

- **Python 3.8+**: Core programming language
- **PyQt6**: GUI framework
- **SQLite3**: Database (built into Python)
- **PyInstaller**: For creating standalone executables

### Database Schema

The application uses a single SQLite table:

```sql
CREATE TABLE prints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    purpose TEXT,
    stl_file_path TEXT,
    stl_link TEXT,
    notes TEXT,
    status TEXT DEFAULT 'To Print',
    priority TEXT DEFAULT 'Normal',
    quantity INTEGER DEFAULT 1,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    completed_at TEXT
)
```

## Troubleshooting

### Ubuntu Issues

**Problem**: `ImportError: libxcb-cursor.so.0: cannot open shared object file`

**Solution**: Install missing Qt dependencies:
```bash
sudo apt update
sudo apt install libxcb-cursor0
```

**Problem**: Permission denied when running scripts

**Solution**: Make scripts executable:
```bash
chmod +x run.sh build_ubuntu.sh
```

### Windows Issues

**Problem**: "Python is not recognized as an internal or external command"

**Solution**: Make sure Python is installed and added to PATH during installation

**Problem**: PyQt6 installation fails

**Solution**: 
```cmd
python -m pip install --upgrade pip
pip install PyQt6
```

### General Issues

**Problem**: Database locked error

**Solution**: Make sure you don't have multiple instances of the application running

**Problem**: Can't save STL files

**Solution**: Check that the application has write permissions in its directory

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is released under the MIT License. Feel free to use, modify, and distribute as needed.

## Support

For issues, questions, or feature requests, please open an issue on the project repository.

## Future Enhancements

Potential features for future versions:
- 🔍 Search functionality
- 📸 Add photos of completed prints
- ⏱️ Time tracking for prints
- 💰 Cost calculation (filament usage)
- 📤 Export/import functionality
- ☁️ Cloud backup integration
- 🖨️ Printer management (if you have multiple printers)
- 📧 Notifications/reminders

## Acknowledgments

Built with love for the 3D printing community! 🎨🖨️

---

**Happy Printing!** 🎉
