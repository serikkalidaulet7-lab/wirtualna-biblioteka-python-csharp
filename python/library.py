from dataclasses import dataclass
from datetime import date


@dataclass
class Book:
    book_id: str
    title: str
    author: str
    is_available: bool = True


@dataclass
class Member:
    member_id: str
    name: str


@dataclass
class Loan:
    book: Book
    member: Member
    borrowed_on: date
    returned_on: date | None = None

    @property
    def is_active(self) -> bool:
        return self.returned_on is None

    def mark_returned(self, returned_on: date) -> None:
        if not self.is_active:
            raise ValueError("To wypożyczenie jest już zamknięte.")
        self.returned_on = returned_on
        self.book.is_available = True


class Library:
    def __init__(self) -> None:
        self.books: dict[str, Book] = {}
        self.members: dict[str, Member] = {}
        self.loans: list[Loan] = []

    def add_book(self, book: Book) -> None:
        if book.book_id in self.books:
            raise ValueError("Książka o takim ID już istnieje.")
        self.books[book.book_id] = book

    def register_member(self, member: Member) -> None:
        if member.member_id in self.members:
            raise ValueError("Czytelnik o takim ID już istnieje.")
        self.members[member.member_id] = member

    def borrow_book(self, book_id: str, member_id: str) -> Loan:
        if book_id not in self.books:
            raise ValueError("Nie znaleziono książki.")
        if member_id not in self.members:
            raise ValueError("Nie znaleziono czytelnika.")

        book = self.books[book_id]
        if not book.is_available:
            raise ValueError("Ta książka jest już wypożyczona.")

        book.is_available = False
        loan = Loan(book, self.members[member_id], date.today())
        self.loans.append(loan)
        return loan

    def return_book(self, book_id: str) -> Loan:
        for loan in self.loans:
            if loan.book.book_id == book_id and loan.is_active:
                loan.mark_returned(date.today())
                return loan
        raise ValueError("Nie ma aktywnego wypożyczenia tej książki.")


def main() -> None:
    library = Library()
    book = Book("B001", "Hobbit", "J.R.R. Tolkien")
    member = Member("M001", "Anna Kowalska")
    library.add_book(book)
    library.register_member(member)

    loan = library.borrow_book(book.book_id, member.member_id)
    print(f"Wypożyczono: {loan.book.title} dla {loan.member.name}.")
    print(f"Czy książka jest dostępna? {book.is_available}")

    library.return_book(book.book_id)
    print(f"Zwrócono: {book.title}.")
    print(f"Czy książka jest dostępna? {book.is_available}")
    print(f"Liczba zapisanych wypożyczeń: {len(library.loans)}")


if __name__ == "__main__":
    main()
