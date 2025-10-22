# Quick Start - Get Up and Running Fast! 🚀

## Just Want to Try It?

**Linux:**
```bash
./run.sh
```

**Windows:**
```cmd
run.bat
```

That's it! The script handles everything - creates a virtual environment, installs what's needed, and launches the app.

## Want It Installed Properly?

**Linux:**
```bash
cd scripts
sudo ./install.sh
```

**Windows:**
Right-click `scripts/install.bat` → "Run as Administrator"

## Where Does My Data Go?

When installed, PlasticLab stores everything in your home directory:
- **Linux:** `~/.plasticlab/`
- **Windows:** `%USERPROFILE%\.plasticlab\`

Your prints, notes, and STL files are all safely tucked away there.

## Good to Know

- **Backups:** Your database is at `~/.plasticlab/plasticlab.db` - back it up occasionally!
- **STL Files:** Stored in `~/.plasticlab/stl_files/` when you upload them
- **Multiple Instances:** Don't run PlasticLab twice at the same time (database doesn't like it)

## Need More Help?

Check out the full [README.md](../README.md) or [INSTALLATION.md](INSTALLATION.md) for details.
