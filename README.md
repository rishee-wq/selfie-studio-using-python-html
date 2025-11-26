# 📷 Modern Selfie Studio - Windows Desktop App

A beautiful Windows desktop application for taking and managing selfies with real-time camera filters.

## Features

✨ **Live Camera Feed** - Access your webcam with a modern UI  
🎨 **Real-time Filters** - Adjust brightness, contrast, and saturation live  
⏱️ **Timer Mode** - 3-second countdown for hands-free photos  
🪞 **Mirror Mode** - Toggle horizontal flip for comfortable framing  
📸 **Gallery** - View recent photos (up to 12)  
💾 **Auto Save** - Photos saved to `Downloads\selfie_studio`  
⚡ **Fast & Responsive** - Built with PyQt6 and WebEngine

## Requirements

- Windows 10 or later
- Python 3.8+
- Webcam

## Setup & Installation

### Quick Start (Automatic)

1. **Double-click `setup.bat`** to install dependencies
   - This creates a virtual environment and installs all packages
   
2. **Double-click `run.bat`** to launch the app
   - The app window will open automatically

### Manual Setup

```powershell
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

## How to Use

1. **Allow Camera Access** - Click "Start" button and grant camera permission in the popup
2. **Adjust Filters** - Use sliders for brightness, contrast, and saturation
3. **Capture Photos** - Click "Click" button or use "3s Timer" for hands-free photos
4. **View Gallery** - Recent photos appear as thumbnails on the right
5. **Download** - Click thumbnails to preview, then "Download" to save

## File Structure

```
selfie_app/
├── main.py              # Main Python app
├── index.html           # Web UI
├── requirements.txt     # Dependencies
├── setup.bat            # One-click setup
├── run.bat              # Launcher script
└── README.md            # This file
```

## Photos Location

All photos are automatically saved to:  
`C:\Users\YourUsername\Downloads\selfie_studio`

## Troubleshooting

**Camera not working?**
- Check if another app is using the camera
- Try restarting the app
- Ensure camera permissions are granted

**Import errors?**
- Run `setup.bat` again to reinstall dependencies
- Make sure you're in the virtual environment: `venv\Scripts\activate.bat`

**App won't start?**
- Check Windows Defender isn't blocking it
- Try running as administrator

## Dependencies

- **PyQt6** (6.6.1) - Desktop GUI framework
- **PyQt6-WebEngine** (6.6.0) - Web view integration
- **Pillow** (10.0.0) - Image processing

## License

Free to use and modify.
