# Library Management System

A console-based Library Management System written in Python using Python's built-in SQLite database engine.
It runs completely locally with zero database server installation and without MySQL Server or MySQL Workbench.

## Features
- Staff login with role-based menus (Librarian and Administrator)
- Book catalogue: add, search, and delete books, with authors and categories
- Member management: register, search, suspend, and renew members
- Issue and return books with automatic due dates and stock updates
- Late fine calculation and fine payment
- Reservation of books that are not available
- Reports: issued books, overdue books, most borrowed books, and fines

## Modules
| Module | File | Purpose |
|---|---|---|
| M1 Authentication | `src/auth.py` | Login and staff accounts |
| M2 Member Management | `src/members.py` | Member records |
| M3 Book Catalogue | `src/books.py` | Books, authors, categories |
| M4 Circulation | `src/circulation.py` | Issue and return |
| M5 Fine Management | `src/fines.py` | Fines and payments |
| M6 Reservation | `src/reservation.py` | Reservations |
| M7 Reports | `src/reports.py` | Reports |

## Folder structure
```
src/        application code (main.py is the entry point)
database/   library_db.sql (SQLite schema) and library_db.sqlite (created automatically on first run)
docs/       diagrams and report
tests/      unit tests
```

## Setup
1. Install Python 3.9 or newer (no external database server or MySQL Workbench required).
2. Optional: initialize `database/library_db.sqlite` explicitly from SQL:
   `sqlite3 database/library_db.sqlite < database/library_db.sql`
   (The application also initializes the schema automatically on first run.)
3. Optional custom database path: set `LMS_DB_PATH` if you want to store the SQLite file elsewhere.
4. Create the first administrator: `python src/main.py --create-admin`
5. Start the program: `python src/main.py`

## Business rules
Loan period 14 days. Borrowing limit 3 books (student), 5 (faculty), 2 (public). Fine Rs. 2 per late day.

## Tests
`python -m unittest discover tests`

## Team
- Member 1: authentication, book catalogue, fines
- Member 2: members, circulation, reservations
- Both: reports

## Reporting a bug
Open an issue in this repository with the steps to reproduce it.
