import unittest
from datetime import date

from library import Book, Library, Member


class LibraryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.library = Library()
        self.book = Book("B001", "Hobbit", "J.R.R. Tolkien")
        self.member = Member("M001", "Anna Kowalska")
        self.library.add_book(self.book)
        self.library.register_member(self.member)

    def test_borrow_and_return_book(self) -> None:
        loan = self.library.borrow_book("B001", "M001")
        self.assertFalse(self.book.is_available)
        self.assertTrue(loan.is_active)
        self.assertEqual(loan.borrowed_on, date.today())

        returned_loan = self.library.return_book("B001")
        self.assertIs(returned_loan, loan)
        self.assertTrue(self.book.is_available)
        self.assertFalse(loan.is_active)
        self.assertEqual(loan.returned_on, date.today())

    def test_cannot_borrow_same_book_twice(self) -> None:
        self.library.borrow_book("B001", "M001")
        with self.assertRaisesRegex(ValueError, "już wypożyczona"):
            self.library.borrow_book("B001", "M001")

    def test_unknown_book_or_member_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "książki"):
            self.library.borrow_book("missing", "M001")
        with self.assertRaisesRegex(ValueError, "czytelnika"):
            self.library.borrow_book("B001", "missing")

    def test_cannot_return_book_without_active_loan(self) -> None:
        with self.assertRaisesRegex(ValueError, "aktywnego wypożyczenia"):
            self.library.return_book("B001")

    def test_duplicate_ids_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Książka o takim ID"):
            self.library.add_book(Book("B001", "Inna", "Autor"))
        with self.assertRaisesRegex(ValueError, "Czytelnik o takim ID"):
            self.library.register_member(Member("M001", "Inna osoba"))


if __name__ == "__main__":
    unittest.main()
