# pyinspect

Lightweight Python project inspection tool.

## Features

- Count Python files
- Count directories
- Count total files
- Count code, comment and blank lines
- Detect external dependencies using AST
- Detect classes, methods and functions
- Detect TODO, FIXME and HACK comments
- Show largest Python files
- Show internal project modules

## Project Structure

```text
pyinspect/
│
├── analyzers/
│   ├── dependencies.py
│   ├── lines.py
│   ├── symbols.py
│   └── todos.py
│
├── inspector.py
├── settings.py
├── main.py
│
├── README.md
├── LICENSE
├── .gitignore
└── requirements.txt
```

## Usage

```bash
python main.py
```

When prompted, enter the path of the Python project to inspect.

Example:

```text
Project path: C:\Projects\Updater
```

## Example Output

```text
Project: updater

Python files: 17
Directories: 14
Total files: 172

Total Python lines: 1233
Code lines: 952
Comments lines: 22
Blank lines: 259

Classes: 5
Methods: 37
Functions: 31

Largest Python Files:
  - ui\config_dialog.py            230
  - ui\launcher_window.py          221
  - ui\launcher_ui.py              108
  - services\launcher_service.py   95
  - core\ini_manager.py            78

Internal Modules (3): core, services, ui

Dependencies (5):
PyQt6, openpyxl, packaging, psutil, win32api

TODOs (0):
```