"""
LMS – Abstraction to Implementation
Translates the OOA models into Python code snippets.
This is not a complete system — it mirrors the designed classes and core logic.
"""

from datetime import date, timedelta
from enum import Enum
from typing import List, Optional


# ─── Enums (from OOA) ────────────────────────────────────────────────────────

class BookStatus(Enum):
    AVAILABLE = "available"
    ISSUED    = "issued"
    RESERVED  = "reserved"
    LOST      = "lost"


class LoanStatus(Enum):
    ACTIVE   = "active"
    RETURNED = "returned"
    OVERDUE  = "overdue"
    RENEWED  = "renewed"


# ─── Book Class ───────────────────────────────────────────────────────────────

class Book:
    DAILY_FINE_RATE = 0.50  # $0.50 per overdue day

    def __init__(self, book_id: str, isbn: str, title: str, author: str,
                 genre: str, publication_year: int):
        self.book_id          = book_id
        self.isbn             = isbn
        self.title            = title
        self.author           = author
        self.genre            = genre
        self.publication_year = publication_year
        self.status           = BookStatus.AVAILABLE

    def is_available(self) -> bool:
        return self.status == BookStatus.AVAILABLE

    def mark_issued(self) -> None:
        if not self.is_available():
            raise ValueError(f"Book '{self.title}' is not available for issuing.")
        self.status = BookStatus.ISSUED

    def mark_returned(self) -> None:
        self.status = BookStatus.AVAILABLE

    def get_details(self) -> str:
        return (f"[{self.book_id}] '{self.title}' by {self.author} "
                f"({self.publication_year}) — Status: {self.status.value}")

    def __repr__(self):
        return self.get_details()


# ─── Member Class ─────────────────────────────────────────────────────────────

class Member:
    MAX_BORROW_LIMIT = 3

    def __init__(self, member_id: str, name: str, email: str, phone: str):
        self.member_id         = member_id
        self.name              = name
        self.email             = email
        self.phone             = phone
        self.registration_date = date.today()
        self._loans: List["Loan"] = []

    def can_borrow(self) -> bool:
        active = [l for l in self._loans if l.status == LoanStatus.ACTIVE]
        return len(active) < self.MAX_BORROW_LIMIT

    def get_active_loans(self) -> List["Loan"]:
        return [l for l in self._loans if l.status == LoanStatus.ACTIVE]

    def get_borrow_history(self) -> List["Loan"]:
        return list(self._loans)

    def _add_loan(self, loan: "Loan") -> None:
        self._loans.append(loan)

    def __repr__(self):
        return f"Member({self.member_id}, {self.name})"


# ─── Fine Class ───────────────────────────────────────────────────────────────

class Fine:
    def __init__(self, fine_id: str, loan: "Loan", amount: float):
        self.fine_id         = fine_id
        self.loan            = loan
        self.amount          = amount
        self.is_paid         = False
        self.calculated_date = date.today()

    def mark_paid(self) -> None:
        self.is_paid = True

    def get_amount(self) -> float:
        return self.amount

    def __repr__(self):
        status = "PAID" if self.is_paid else "UNPAID"
        return f"Fine(${self.amount:.2f}, {status})"


# ─── Loan Class ───────────────────────────────────────────────────────────────

class Loan:
    LOAN_PERIOD_DAYS = 14

    def __init__(self, loan_id: str, book: Book, member: Member):
        self.loan_id     = loan_id
        self.book        = book
        self.member      = member
        self.issue_date  = date.today()
        self.due_date    = date.today() + timedelta(days=self.LOAN_PERIOD_DAYS)
        self.return_date: Optional[date] = None
        self.status      = LoanStatus.ACTIVE
        self.fine: Optional[Fine] = None

    def is_overdue(self) -> bool:
        check_date = self.return_date or date.today()
        return check_date > self.due_date

    def get_days_overdue(self) -> int:
        if not self.is_overdue():
            return 0
        check_date = self.return_date or date.today()
        return (check_date - self.due_date).days

    def compute_fine(self) -> float:
        return self.get_days_overdue() * Book.DAILY_FINE_RATE

    def renew(self) -> None:
        if self.status != LoanStatus.ACTIVE:
            raise ValueError("Only active loans can be renewed.")
        self.due_date = date.today() + timedelta(days=self.LOAN_PERIOD_DAYS)
        self.status   = LoanStatus.RENEWED

    def __repr__(self):
        return (f"Loan({self.loan_id}: '{self.book.title}' "
                f"-> {self.member.name}, due {self.due_date})")


# ─── LoanService (Business Logic) ────────────────────────────────────────────

class LoanService:
    """Orchestrates borrow and return workflows."""

    def __init__(self):
        self._loans: List[Loan] = []
        self._fine_counter      = 0
        self._loan_counter      = 0

    def issue_book(self, member: Member, book: Book) -> Loan:
        if not book.is_available():
            raise ValueError(f"'{book.title}' is not available.")
        if not member.can_borrow():
            raise ValueError(f"{member.name} has reached the borrow limit.")

        self._loan_counter += 1
        loan_id = f"LOAN-{self._loan_counter:04d}"

        loan = Loan(loan_id, book, member)
        book.mark_issued()
        member._add_loan(loan)
        self._loans.append(loan)

        print(f"[ISSUED] {loan}")
        return loan

    def process_return(self, loan: Loan) -> Optional[Fine]:
        if loan.status != LoanStatus.ACTIVE:
            raise ValueError("This loan is not currently active.")

        loan.return_date = date.today()
        loan.status      = LoanStatus.RETURNED
        loan.book.mark_returned()

        fine = None
        if loan.is_overdue():
            self._fine_counter += 1
            fine_id = f"FINE-{self._fine_counter:04d}"
            amount  = loan.compute_fine()
            fine    = Fine(fine_id, loan, amount)
            loan.fine = fine
            print(f"[RETURNED — OVERDUE] {loan.book.title} | {fine}")
        else:
            print(f"[RETURNED — ON TIME] {loan.book.title}")

        return fine


# ─── Librarian Class ──────────────────────────────────────────────────────────

class Librarian:
    def __init__(self, librarian_id: str, name: str, email: str):
        self.librarian_id = librarian_id
        self.name         = name
        self.email        = email
        self._catalog: List[Book]     = []
        self._members: List[Member]   = []
        self._service                 = LoanService()

    def add_book(self, book: Book) -> None:
        self._catalog.append(book)
        print(f"[CATALOG] Added: {book.get_details()}")

    def remove_book(self, book_id: str) -> None:
        self._catalog = [b for b in self._catalog if b.book_id != book_id]
        print(f"[CATALOG] Removed book ID: {book_id}")

    def register_member(self, member: Member) -> None:
        self._members.append(member)
        print(f"[MEMBER] Registered: {member}")

    def issue_book(self, member: Member, book: Book) -> Loan:
        return self._service.issue_book(member, book)

    def process_return(self, loan: Loan) -> Optional[Fine]:
        return self._service.process_return(loan)

    def search_book(self, query: str) -> List[Book]:
        q = query.lower()
        results = [b for b in self._catalog
                   if q in b.title.lower() or q in b.author.lower() or q in b.isbn]
        return results

    def generate_overdue_report(self) -> None:
        print("\n--- Overdue Report ---")
        overdue = [l for l in self._service._loans
                   if l.status == LoanStatus.ACTIVE and l.is_overdue()]
        if not overdue:
            print("  No overdue loans.")
        for loan in overdue:
            print(f"  {loan} | Days overdue: {loan.get_days_overdue()} "
                  f"| Fine: ${loan.compute_fine():.2f}")
        print("----------------------\n")


# ─── Demo / Usage Example ─────────────────────────────────────────────────────

if __name__ == "__main__":
    # Setup
    librarian = Librarian("LIB-001", "Alice Johnson", "alice@library.org")

    book1 = Book("B001", "978-0-06-112008-4", "To Kill a Mockingbird",
                 "Harper Lee", "Fiction", 1960)
    book2 = Book("B002", "978-0-7432-7356-5", "1984",
                 "George Orwell", "Dystopian", 1949)

    librarian.add_book(book1)
    librarian.add_book(book2)

    member = Member("M001", "John Doe", "john@example.com", "555-1234")
    librarian.register_member(member)

    print("\n--- Search ---")
    results = librarian.search_book("1984")
    for r in results:
        print(" ", r)

    print("\n--- Issue ---")
    loan = librarian.issue_book(member, book2)

    print("\n--- Member Status ---")
    print(f"  Active loans: {member.get_active_loans()}")
    print(f"  Can borrow more: {member.can_borrow()}")

    print("\n--- Return ---")
    fine = librarian.process_return(loan)
    if fine:
        print(f"  Fine due: {fine}")

    librarian.generate_overdue_report()
