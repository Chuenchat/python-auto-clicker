# Python Auto Clicker

A simple and user-friendly auto clicker application built with Python and Tkinter.

## Features

- **Customizable Click Interval**: Set hours, minutes, seconds, and milliseconds
- **Multiple Mouse Buttons**: Support for left, right, and middle mouse buttons
- **Click Types**: Single or double clicks
- **Global Hotkey**: Press F6 to start/stop from anywhere
- **Clean GUI**: Easy-to-use interface with real-time status
- **Safe Threading**: Non-blocking operation using background threads

## Requirements

- Python 3.6 or higher
- PyAutoGUI
- pynput

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python auto_clicker.py
```

2. Configure your settings:
   - Set the click interval (hours, minutes, seconds, milliseconds)
   - Choose the mouse button (left, right, middle)
   - Select click type (single or double)

3. Start clicking:
   - Click the "Start (F6)" button, or
   - Press F6 on your keyboard (works even when the window is not focused)

4. Stop clicking:
   - Click the "Stop (F6)" button, or
   - Press F6 again

## Safety Notes

- Use responsibly and only for legitimate automation tasks
- Be careful with very short intervals as they may cause system strain
- The minimum interval is 1 millisecond
- You can always stop the clicker with F6 hotkey

## How It Works

The auto clicker uses:
- **tkinter** for the GUI
- **pyautogui** for simulating mouse clicks
- **pynput** for global hotkey detection
- **threading** for non-blocking click operations

## Troubleshooting

**Issue**: Hotkey (F6) not working
- Make sure the application has proper permissions
- On some systems, you may need to run with administrator privileges

**Issue**: Clicks not registering
- Check if PyAutoGUI has the necessary permissions
- Verify the click interval is not too fast for your system

**Issue**: Application crashes
- Ensure all dependencies are properly installed
- Check Python version compatibility (3.6+)

## License

This project is provided as-is for educational and personal automation purposes.
