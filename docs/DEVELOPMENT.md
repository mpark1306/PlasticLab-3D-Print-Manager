# Development Guide

Want to hack on PlasticLab? Cool! Here's what you need to know.

## How It's Built

PlasticLab is pretty straightforward:
- **Frontend:** PyQt6 (the GUI stuff)
- **Backend:** SQLite (stores all your prints)
- **Python 3.8+** (because who wants to deal with old Python?)

### The Code

**`plasticlab/database.py`** - All the database magic
- Stores and retrieves print projects
- Handles stats and filtering
- Makes sure your data doesn't disappear

**`plasticlab/main.py`** - The visual stuff
- Main window with the table of prints
- Add/edit dialogs
- Handles clicking on files and links
- Makes things look pretty with that dark theme

### How Data Flows

It's simple:
```
You click something → GUI reacts → Database updates → Table refreshes
```

For example, adding a print:
1. Click "Add Print"
2. Fill out the form
3. Click "Save"
4. App checks you at least gave it a name
5. Saves to database
6. Copies your STL file to `~/.plasticlab/stl_files/`
7. Updates the table

That's it!

## Getting Set Up for Development

**What you need:**
- Python 3.8+ 
- pip (you probably already have this)

**Steps:**

1. **Grab the code**
   ```bash
   git clone <your-fork>
   cd PlasticLab
   ```

2. **Set up a virtual environment** (keeps things clean)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install the dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run it!**
   ```bash
   python -m plasticlab.main
   ```

Or just use `./run.sh` (Linux) or `run.bat` (Windows) - it does all of this for you.

## Want to Add a Feature?

### Adding a New Field

Let's say you want to track print time or filament color:

1. **Update the database** (`plasticlab/database.py`):
   - Add the field to `create_tables()`
   - Update `add_print()` and `update_print()` methods

2. **Update the GUI** (`plasticlab/main.py`):
   - Add an input field to the add/edit dialog
   - Update `save_print()` to include your new field
   - Add a column to the table if needed

3. **Update GUI** (`main.py`):
   - Add widget in `AddEditPrintDialog.setup_ui()`
   - Update `save_print()` to include new field
   - Update `load_print_data()` for editing
   - Update table in `MainWindow` if needed

### Example: Adding "Filament Color" Field

**Step 1**: Update `database.py`
```python
# In create_tables()
filament_color TEXT,

# In add_print()
def add_print(self, ..., filament_color: str = "", ...):
    self.cursor.execute("""
        INSERT INTO prints (..., filament_color, ...)
        VALUES (..., ?, ...)
    """, (..., filament_color, ...))

# In update_print()
if filament_color is not None:
    updates.append("filament_color = ?")
    values.append(filament_color)
```

**Step 2**: Update `main.py`
```python
# In AddEditPrintDialog.setup_ui()
self.color_input = QLineEdit()
form_layout.addRow("Filament Color:", self.color_input)

# In save_print()
color = self.color_input.text().strip()
self.db.add_print(..., filament_color=color, ...)

# In load_print_data()
self.color_input.setText(print_data['filament_color'] or "")
```

## Testing

### Manual Testing Checklist

- [ ] Add new print project
- [ ] Edit existing project
- [ ] Delete project
- [ ] Upload STL file
- [ ] Add STL link
- [ ] Change status
- [ ] Change priority
- [ ] Filter by status
- [ ] Verify file storage in `stl_files/`
- [ ] Check database updates
- [ ] Test with empty fields
- [ ] Test with special characters
- [ ] Test quantity changes

### Database Testing

Use SQLite command line or DB Browser for SQLite:
```bash
sqlite3 plasticlab.db
.schema prints
SELECT * FROM prints;
```

## Building for Distribution

### Ubuntu
```bash
./build_ubuntu.sh
```

Output: `dist/PlasticLab`

### Windows
```cmd
build_windows.bat
```

Output: `dist\PlasticLab.exe`

### Customizing the Build

Edit `PlasticLab.spec` to:
- Add application icon
- Include additional data files
- Exclude unnecessary modules
- Customize executable name

## Common Development Tasks

### Debugging

Add debug prints:
```python
import sys
print(f"DEBUG: {variable_name}", file=sys.stderr)
```

Run with console visible:
```python
# In PlasticLab.spec, change:
console=True  # Instead of False
```

### Database Migrations

When changing the schema:
1. Backup existing database
2. Update `create_tables()` method
3. Write migration code if needed:
   ```python
   # Check if column exists
   self.cursor.execute("PRAGMA table_info(prints)")
   columns = [col[1] for col in self.cursor.fetchall()]
   
   if 'new_field' not in columns:
       self.cursor.execute("ALTER TABLE prints ADD COLUMN new_field TEXT")
   ```

### Performance Optimization

For large datasets:
- Add database indexes
- Implement pagination
- Use lazy loading for files
- Cache frequently accessed data

Example index:
```python
self.cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_status 
    ON prints(status)
""")
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where possible
- Document complex functions with docstrings
- Keep functions focused and small
- Use meaningful variable names

## Dependencies

### Required
- **PyQt6**: GUI framework
- **sqlite3**: Database (built-in)

### Development
- **pyinstaller**: For building executables

### Optional Future
- **Pillow**: For image handling
- **requests**: For downloading STL files from URLs
- **matplotlib**: For usage statistics visualization

## Troubleshooting Development Issues

### PyQt6 Import Errors
```bash
pip uninstall PyQt6
pip install PyQt6 --no-cache-dir
```

### Database Lock Issues
Close all application instances before running again.

### Build Failures
```bash
# Clean build artifacts
rm -rf build dist __pycache__ plasticlab/__pycache__
```

## Contributing Guidelines

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Update documentation
5. Submit pull request

## Resources

- [PyQt6 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt6/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [PyInstaller Manual](https://pyinstaller.org/en/stable/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

## Future Roadmap

Potential features to implement:
- [ ] Search and advanced filtering
- [ ] Export to CSV/JSON
- [ ] Import from CSV
- [ ] Print time estimation
- [ ] Filament cost tracking
- [ ] Multiple printer support
- [ ] Cloud backup integration
- [ ] Dark mode theme
- [ ] Keyboard shortcuts
- [ ] Drag-and-drop file upload
- [ ] Print history tracking
- [ ] Tags/categories system
