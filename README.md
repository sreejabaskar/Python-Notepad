# Python Notepad

A lightweight desktop text editor built using Python and Tkinter.

Python Notepad provides a simple interface for creating, editing, formatting and saving text documents. It includes customizable themes, font settings and keyboard shortcuts.

## Features

### File Management
- Create new documents
- Open existing text files
- Save documents
- Save As functionality
- Unsaved changes warning

### Text Editing
- Cut, Copy and Paste
- Undo and Redo
- Select All
- Keyboard shortcuts

### Text Formatting
- Multiple font families
- Adjustable font sizes
- Bold and Italic formatting

### User Interface
- Light and Dark themes
- Word Wrap
- Horizontal and Vertical scrollbars
- Live status bar
- Custom application icon
## Screenshots

### Light Theme
![Light Theme](screenshots/light-theme.png)

### Dark Theme
![Dark Theme](screenshots/dark-theme.png)

### Text Formatting
![Formatting](screenshots/formatting.png)

## Technologies Used

- Python
- Tkinter
- Pillow
- PyInstaller

## Project Structure

```text
Python_Notepad/
│
├── app.py
├── create_icon.py
├── notepad.ico
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Python_Notepad
```

3. Install Pillow:

```bash
pip install Pillow
```

4. Run the application:

```bash
python app.py
```

## Build Windows Executable

Install PyInstaller:

```bash
pip install pyinstaller
```

Build the executable:

```bash
pyinstaller --onefile --windowed --name "Python Notepad" --icon=notepad.ico --add-data "notepad.ico;." app.py
```

The executable will be generated inside the `dist` folder.

## Application

Python Notepad is designed as a simple desktop text editor for everyday document creation and editing.

## Author

Sreeja Baskar

BCA – Cyber Security