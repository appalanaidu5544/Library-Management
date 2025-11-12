# File: src/library.py
from datetime import datetime, timedelta
from .book import Book
from .borrower import Borrower, BorrowedRecord

class Library:
    def __init__(self):
        self.books: list[Book] = []
        self.borrowers: list[Borrower] = []

    # ---------------- Book Management ----------------
    def add_book(self, book: Book):
        # If same ISBN exists, increase quantity
        existing = self.find_book_by_isbn(book.isbn)
        if existing:
            existing.update_quantity(existing.quantity + book.quantity)
        else:
            self.books.append(book)

    def remove_book(self, isbn: str) -> bool:
        for i, b in enumerate(self.books):
            if b.isbn == isbn:
                del self.books[i]
                return True
        return False

    def update_book(self, isbn: str, **kwargs) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b:
            return False
        if 'title' in kwargs:
            b.title = kwargs['title']
        if 'author' in kwargs:
            b.author = kwargs['author']
        if 'genre' in kwargs:
            b.genre = kwargs['genre']
        if 'quantity' in kwargs:
            b.update_quantity(int(kwargs['quantity']))
        return True

    def find_book_by_isbn(self, isbn: str):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def search_books(self, *, title=None, author=None, genre=None) -> list[Book]:
        results = [b for b in self.books if b.matches(title=title, author=author, genre=genre)]
        return results

    # ---------------- Borrower Management ----------------
    def add_borrower(self, borrower: Borrower):
        if self.find_borrower(borrower.membership_id):
            raise ValueError("Membership ID already exists")
        self.borrowers.append(borrower)

    def remove_borrower(self, membership_id: str) -> bool:
        for i, br in enumerate(self.borrowers):
            if br.membership_id == membership_id:
                del self.borrowers[i]
                return True
        return False

    def update_borrower(self, membership_id: str, **kwargs) -> bool:
        b = self.find_borrower(membership_id)
        if not b:
            return False
        if 'name' in kwargs:
            b.name = kwargs['name']
        if 'contact' in kwargs:
            b.update_contact(kwargs['contact'])
        return True

    def find_borrower(self, membership_id: str):
        for br in self.borrowers:
            if br.membership_id == membership_id:
                return br
        return None

    # ---------------- Borrowing / Returning ----------------
    def borrow_book(self, membership_id: str, isbn: str, days: int = 14) -> bool:
        borrower = self.find_borrower(membership_id)
        if not borrower:
            raise ValueError("Borrower not found")
        book = self.find_book_by_isbn(isbn)
        if not book:
            raise ValueError("Book not found")
        if book.quantity <= 0:
            return False
        # decrement and attach record
        book.quantity -= 1
        due_date = datetime.now() + timedelta(days=days)
        borrower.borrow(BorrowedRecord(isbn=book.isbn, title=book.title, due_date=due_date))
        return True

    def return_book(self, membership_id: str, isbn: str) -> bool:
        borrower = self.find_borrower(membership_id)
        if not borrower:
            raise ValueError("Borrower not found")
        if not borrower.has_borrowed(isbn):
            return False
        # increase book quantity
        book = self.find_book_by_isbn(isbn)
        if book:
            book.quantity += 1
        borrower.return_book(isbn)
        return True

    def list_overdue(self) -> list[tuple[Borrower, BorrowedRecord]]:
        now = datetime.now()
        overdue = []
        for br in self.borrowers:
            for rec in br.borrowed:
                if rec.is_overdue(now):
                    overdue.append((br, rec))
        return overdue

    # ---------------- Utilities ----------------
    def show_book_summary(self):
        lines = []
        for b in self.books:
            lines.append(f"{b.title} | {b.author} | ISBN:{b.isbn} | Genre:{b.genre} | Qty:{b.quantity}")
        return "\n".join(lines)

