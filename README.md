# drvr. - Move Modern

A modern ride-sharing application built with customtkinter and interactive map functionality.

## Quick Start

### Windows Users
1. **Double-click `run.bat`** - This will automatically install all dependencies and launch the app
2. Wait for the dependencies to install (first run only)
3. The application will start automatically

### Manual Setup (Advanced)
If you prefer to set up manually:

```bash
pip install -r requirements.txt
python uche_project.py
```

## Requirements
- Python 3.8 or higher
- Internet connection (for first-time dependency installation)

## Dependencies
- **customtkinter** (5.2.2) - Modern GUI framework for tkinter
- **tkintermapview** (1.29) - Interactive map widget for tkinter

## Features
- Interactive map view with marker placement
- Multiple ride tier options (drvrX, drvrComfort, drvrLUXE)
- Dynamic fare estimation based on distance
- Real-time driver matching simulation
- Responsive threading for smooth UI

## File Structure
```
uche_project_bundle/
├── uche_project.py         # Main application
├── requirements.txt        # Python dependencies
├── run.bat                 # Windows launcher script
└── README.md              # This file
```

## Troubleshooting

**"pip is not recognized"**
- Make sure Python is installed and added to your system PATH
- Download Python from https://www.python.org/

**Dependencies won't install**
- Check your internet connection
- Try running as Administrator (right-click run.bat → Run as administrator)
- Manually run: `pip install -r requirements.txt`

**Application won't start**
- Ensure Python version is 3.8 or higher
- Check that all dependencies installed successfully
- Try running `python uche_project.py` manually to see error messages

## Support
For issues or questions, contact the developer.
