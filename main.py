# File: main.py (entry point)
# Place this at project root. It imports src as package (run with PYTHONPATH or from project root).
import sys
from datetime import datetime

from src.library import Library
from src.book import Book
from src.borrower import Borrower


def prompt(msg: str, required: bool = True):
    while True:
        val = input(msg).strip()
        if not val and required:
            print("This field is required.")
            continue
        return val


def main():
    lib = Library()
    # seed with some sample books
    lib.add_book(Book("The Pragmatic Programmer", "Andy Hunt", "978-0201616224", "Programming", 3))
    lib.add_book(Book("Clean Code", "Robert C. Martin", "978-0132350884", "Programming", 2))

    while True:
        print("\n--- VENHAN Library ---")
        print("1. Add Book\n2. Update Book\n3. Remove Book\n4. List Books\n5. Search Books")
        print("6. Add Borrower\n7. Update Borrower\n8. Remove Borrower\n9. List Borrowers")
        print("10. Borrow Book\n11. Return Book\n12. List Overdue\n0. Exit")
        choice = prompt("Enter choice: ")
        try:
            if choice == '0':
                print("Goodbye!")
                break
            elif choice == '1':
                title = prompt("Title: ")
                author = prompt("Author: ")
                isbn = prompt("ISBN: ")
                genre = prompt("Genre: ")
                qty = int(prompt("Quantity: "))
                lib.add_book(Book(title, author, isbn, genre, qty))
                print("Book added/updated.")
            elif choice == '2':
                isbn = prompt("ISBN of book to update: ")
                title = input("New title (leave blank to keep): ").strip()
                author = input("New author (leave blank to keep): ").strip()
                genre = input("New genre (leave blank to keep): ").strip()
                qty = input("New quantity (leave blank to keep): ").strip()
                kwargs = {}
                if title: kwargs['title'] = title
                if author: kwargs['author'] = author
                if genre: kwargs['genre'] = genre
                if qty: kwargs['quantity'] = int(qty)
                ok = lib.update_book(isbn, **kwargs)
                print("Updated." if ok else "Book not found.")
            elif choice == '3':
                isbn = prompt("ISBN to remove: ")
                ok = lib.remove_book(isbn)
                print("Removed." if ok else "Book not found.")
            elif choice == '4':
                print(lib.show_book_summary() or "No books available.")
            elif choice == '5':
                title = input("Search title (partial, optional): ").strip() or None
                author = input("Search author (partial, optional): ").strip() or None
                genre = input("Search genre (partial, optional): ").strip() or None
                results = lib.search_books(title=title, author=author, genre=genre)
                if not results:
                    print("No results.")
                else:
                    for r in results:
                        print(f"{r.title} | {r.author} | ISBN:{r.isbn} | Genre:{r.genre} | Qty:{r.quantity}")
            elif choice == '6':
                name = prompt("Borrower name: ")
                contact = prompt("Contact: ")
                mid = prompt("Membership ID: ")
                try:
                    lib.add_borrower(Borrower(name, contact, mid))
                    print("Borrower added.")
                except ValueError as e:
                    print("Error:", e)
            elif choice == '7':
                mid = prompt("Membership ID to update: ")
                name = input("New name (leave blank): ").strip()
                contact = input("New contact (leave blank): ").strip()
                kwargs = {}
                if name: kwargs['name'] = name
                if contact: kwargs['contact'] = contact
                ok = lib.update_borrower(mid, **kwargs)
                print("Updated." if ok else "Borrower not found.")
            elif choice == '8':
                mid = prompt("Membership ID to remove: ")
                ok = lib.remove_borrower(mid)
                print("Removed." if ok else "Borrower not found.")
            elif choice == '9':
                if not lib.borrowers:
                    print("No borrowers.")
                for br in lib.borrowers:
                    print(f"{br.name} | ID:{br.membership_id} | Contact:{br.contact} | Borrowed:{len(br.borrowed)}")
            elif choice == '10':
                mid = prompt("Membership ID: ")
                isbn = prompt("ISBN to borrow: ")
                try:
                    ok = lib.borrow_book(mid, isbn)
                    print("Borrowed successfully." if ok else "Book not available.")
                except ValueError as e:
                    print("Error:", e)
            elif choice == '11':
                mid = prompt("Membership ID: ")
                isbn = prompt("ISBN to return: ")
                try:
                    ok = lib.return_book(mid, isbn)
                    print("Returned." if ok else "This borrower did not borrow that ISBN.")
                except ValueError as e:
                    print("Error:", e)
            elif choice == '12':
                overdue = lib.list_overdue()
                if not overdue:
                    print("No overdue records.")
                else:
                    for br, rec in overdue:
                        print(f"{br.name} ({br.membership_id}) - {rec.title} - Due: {rec.due_date.date()}")
            else:
                print("Unknown choice.")
        except Exception as e:
            print("An error occurred:", e)


if __name__ == '__main__':
    # Simple check so that src is importable when running main.py from project root
    # Run with: python main.py (project root should contain main.py and folder src/)
    main()