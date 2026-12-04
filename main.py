"""
Library Management System - beginner-friendly console application.
Run: python main.py
Data is stored in a local JSON file (library_data.json).
"""
import json
import os
from datetime import date, timedelta

DATA_FILE = "library_data.json"
DEFAULT_DATA = {"books": [], "members": [], "loans": []}

def load_data():
    if not os.path.exists(DATA_FILE):
        return DEFAULT_DATA.copy()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return DEFAULT_DATA.copy()

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def next_id(items, key):
    return max((item[key] for item in items), default=0) + 1

def add_book(data):
    title = input("Book title: ").strip()
    author = input("Author: ").strip()
    try:
        copies = int(input("Number of copies: "))
        if copies < 0:
            raise ValueError
    except ValueError:
        print("Enter a valid non-negative whole number.")
        return
    data["books"].append({
        "book_id": next_id(data["books"], "book_id"),
        "title": title, "author": author,
        "total_copies": copies, "available_copies": copies
    })
    save_data(data)
    print("Book added successfully.")

def list_books(data):
    if not data["books"]:
        print("Library is currently empty. Please add a book.")
        return
    print("\nID | Title | Author | Available / Total")
    for book in data["books"]:
        print(f'{book["book_id"]} | {book["title"]} | {book["author"]} | '
              f'{book["available_copies"]}/{book["total_copies"]}')

def register_member(data):
    name = input("Member name: ").strip()
    email = input("Email: ").strip()
    if not name or not email:
        print("Name and email are required.")
        return
    data["members"].append({
        "member_id": next_id(data["members"], "member_id"),
        "name": name, "email": email
    })
    save_data(data)
    print("Member registered successfully.")

def issue_book(data):
    try:
        member_id = int(input("Member ID: "))
        book_id = int(input("Book ID: "))
    except ValueError:
        print("IDs must be numbers.")
        return
    member = next((m for m in data["members"] if m["member_id"] == member_id), None)
    book = next((b for b in data["books"] if b["book_id"] == book_id), None)
    if not member:
        print("Member not found.")
        return
    if not book:
        print("Book not found.")
        return
    if book["available_copies"] <= 0:
        print("This book is currently unavailable.")
        return
    today = date.today()
    loan = {
        "loan_id": next_id(data["loans"], "loan_id"),
        "member_id": member_id, "book_id": book_id,
        "issue_date": today.isoformat(),
        "due_date": (today + timedelta(days=14)).isoformat(),
        "return_date": None
    }
    data["loans"].append(loan)
    book["available_copies"] -= 1
    save_data(data)
    print(f'Book issued. Due date: {loan["due_date"]}')

def return_book(data):
    try:
        loan_id = int(input("Loan ID: "))
    except ValueError:
        print("Loan ID must be a number.")
        return
    loan = next((l for l in data["loans"]
                 if l["loan_id"] == loan_id and l["return_date"] is None), None)
    if not loan:
        print("Active loan not found.")
        return
    loan["return_date"] = date.today().isoformat()
    book = next(b for b in data["books"] if b["book_id"] == loan["book_id"])
    book["available_copies"] += 1
    save_data(data)
    print("Book returned successfully.")

def list_members(data):
    if not data["members"]:
        print("No members registered.")
        return
    for member in data["members"]:
        print(f'{member["member_id"]}: {member["name"]} ({member["email"]})')

def menu():
    data = load_data()
    actions = {
        "1": add_book, "2": list_books, "3": register_member,
        "4": issue_book, "5": return_book, "6": list_members
    }
    while True:
        print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
        print("1. Add book")
        print("2. View/search all books")
        print("3. Register member")
        print("4. Issue book")
        print("5. Return book")
        print("6. View members")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Thank you. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(data)
        else:
            print("Invalid choice. Select 0-6.")

if __name__ == "__main__":
    menu()
