# Library Management System

A beginner-friendly Python console application for managing a small library.

## Features
- Add and view books
- Register and view library members
- Issue a book (checks member, book and available copies)
- Return an issued book
- Automatically stores records in `library_data.json`
- Calculates a 14-day due date

## Requirements
- Python 3.9 or later
- No external Python packages are required

## Run the project
1. Install Python and ensure it is available from the terminal.
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:

```bash
python main.py
```

On some Windows installations, use `py main.py`.

## Menu
1. Add book
2. View books
3. Register member
4. Issue book
5. Return book
6. View members
0. Exit

## Data storage
The application creates `library_data.json` in the project folder when records are saved.
This is a small academic demonstration, not a production library system.
