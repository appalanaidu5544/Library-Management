# Project: VENHAN Library Management (Python)
# Files included below. Save each section to the corresponding file path.

# File: src/book.py
class Book:
    def __init__(self, title: str, author: str, isbn: str, genre: str, quantity: int = 1):
        self.title = title.strip()
        self.author = author.strip()
        self.isbn = isbn.strip()
        self.genre = genre.strip()
        self.quantity = int(quantity)

    def is_available(self) -> bool:
        return self.quantity > 0

    def update_quantity(self, new_quantity: int):
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity = int(new_quantity)

    def matches(self, *, title=None, author=None, genre=None, isbn=None) -> bool:
        if title and title.lower() not in self.title.lower():
            return False
        if author and author.lower() not in self.author.lower():
            return False
        if genre and genre.lower() not in self.genre.lower():
            return False
        if isbn and isbn != self.isbn:
            return False
        return True

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r}, isbn={self.isbn!r}, genre={self.genre!r}, quantity={self.quantity})"