"""Configuration and business rules for the Library Management System."""
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DEFAULT_DB_PATH = os.path.join(BASE_DIR, "database", "library_db.sqlite")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "library_db.sql")

DB_CONFIG = {
    "db_path": os.getenv("LMS_DB_PATH", DEFAULT_DB_PATH),
    "schema_path": os.getenv("LMS_SCHEMA_PATH", SCHEMA_PATH),
}

# Business rules agreed in Section 2.5 of the report.
LOAN_DAYS = 14                 # number of days a book can be kept
FINE_PER_DAY = 2               # fine in rupees for each late day
BORROW_LIMIT = {               # maximum books a member can hold at one time
    "Student": 3,
    "Faculty": 5,
    "Public": 2,
}
