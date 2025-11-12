# File: src/borrower.py
from datetime import datetime

class BorrowedRecord:
    def __init__(self, isbn: str, title: str, due_date: datetime):
        self.isbn = isbn
        self.title = title
        self.due_date = due_date

    def is_overdue(self, now: datetime = None) -> bool:
        now = now or datetime.now()
        return now.date() > self.due_date.date()

    def __repr__(self):
        return f"BorrowedRecord(isbn={self.isbn!r}, title={self.title!r}, due_date={self.due_date.date()})"


class Borrower:
    def __init__(self, name: str, contact: str, membership_id: str):
        self.name = name.strip()
        self.contact = contact.strip()
        self.membership_id = membership_id.strip()
        self.borrowed: list[BorrowedRecord] = []

    def borrow(self, record: BorrowedRecord):
        self.borrowed.append(record)

    def return_book(self, isbn: str) -> bool:
        for i, rec in enumerate(self.borrowed):
            if rec.isbn == isbn:
                del self.borrowed[i]
                return True
        return False

    def has_borrowed(self, isbn: str) -> bool:
        return any(rec.isbn == isbn for rec in self.borrowed)

    def update_contact(self, new_contact: str):
        self.contact = new_contact.strip()

    def __repr__(self):
        return f"Borrower(name={self.name!r}, membership_id={self.membership_id!r}, contact={self.contact!r}, borrowed={self.borrowed})"
