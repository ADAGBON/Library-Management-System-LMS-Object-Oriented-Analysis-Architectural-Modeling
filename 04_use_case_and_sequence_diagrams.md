# LMS – Use Case & Sequence Diagrams

---

## PART A: Use Case Diagrams

### Use Case Diagram 1 – Member Actions

```
                        Library Management System
  ┌─────────────────────────────────────────────────────────────────┐
  │                                                                 │
  │   (UC01) Search Book ◄────────────────────────────────┐        │
  │                                                        │        │
  │   (UC02) Borrow Book ◄─────────────────────────────┐  │        │
  │              │                                      │  │        │
  │              └──«include»──► (UC01) Search Book     │  │        │
  │                                                     │  │        │
  │   (UC03) Return Book ◄──────────────────────────┐   │  │        │
  │              │                                  │   │  │        │
  │              └──«extend»───► (UC13) Apply Fine  │   │  │        │
  │                                                 │   │  │        │
  │   (UC04) View History ◄─────────────────────────┤   │  │        │
  │                                                 │   │  │        │
  │   (UC05) Renew Book ◄───────────────────────────┘   │  │        │
  │                                                      │  │        │
  └─────────────────────────────────────────────────────-┘--┘--------┘
                                                          │  │
                                                      [Member]
```

### Use Case Diagram 2 – Librarian Actions

```
                        Library Management System
  ┌─────────────────────────────────────────────────────────────────┐
  │                                                                 │
  │   (UC06) Add Book        ◄────────────────────────────────┐    │
  │   (UC07) Remove Book     ◄─────────────────────────────┐  │    │
  │   (UC08) Register Member ◄──────────────────────────┐  │  │    │
  │   (UC09) Issue Book      ◄──────────────────────────┤  │  │    │
  │              │                                      │  │  │    │
  │              └──«include»──► (UC01) Search Book     │  │  │    │
  │   (UC10) Process Return  ◄──────────────────────────┤  │  │    │
  │              │                                      │  │  │    │
  │              └──«extend»───► (UC13) Apply Fine      │  │  │    │
  │   (UC11) Generate Report ◄──────────────────────────┘  │  │    │
  │                                                         │  │    │
  └─────────────────────────────────────────────────────────┘--┘----┘
                                                            │  │
                                                       [Librarian]
```

---

## PART B: Sequence Diagrams

---

### Sequence Diagram 1 – Borrow Book (UC02)

**Actors/Objects:** Member, UI, LoanService, BookService, LoanRepository, BookRepository

```
Member        UI           LoanService     BookService    LoanRepo    BookRepo
  │            │                │               │             │           │
  │─searchBook─►               │               │             │           │
  │            │──searchBook()─►               │             │           │
  │            │               │──findByTitle()────────────────────────►  │
  │            │               │               │             │    ◄──result
  │            │               │◄──────────────────────────results        │
  │◄─show results              │               │             │           │
  │            │                │               │             │           │
  │─borrowBook─►               │               │             │           │
  │            │──issueBook()──►               │             │           │
  │            │               │──checkAvail()─►             │           │
  │            │               │               │──findById()────────────► │
  │            │               │               │◄──────────────────book   │
  │            │               │◄──available=true            │           │
  │            │               │──checkLimit()──────────────►│           │
  │            │               │◄────────────────────────────count=2      │
  │            │               │  (limit OK)   │             │           │
  │            │               │──save(Loan)───────────────► │           │
  │            │               │◄────────────────────────────loanId       │
  │            │               │──updateStatus(ISSUED)──────────────────► │
  │            │               │◄────────────────────────────────────── ok│
  │            │◄──Loan created │               │             │           │
  │◄─confirmation              │               │             │           │
  │            │               │               │             │           │
```

**Narrative:**
1. Member searches and selects a book.
2. Member clicks "Borrow."
3. `LoanService.issueBook()` is called.
4. It checks availability via `BookService` → `BookRepository`.
5. It checks the member's active loan count via `LoanRepository`.
6. If both pass, a `Loan` record is saved and the book status is updated to `ISSUED`.
7. A confirmation is returned to the UI.

---

### Sequence Diagram 2 – Return Book (UC03)

**Actors/Objects:** Librarian, UI, LoanService, LoanRepository, BookRepository, FineService

```
Librarian     UI           LoanService    LoanRepo     BookRepo    FineService
  │            │                │              │            │            │
  │─scanReturn─►               │              │            │            │
  │            │─processReturn()►             │            │            │
  │            │               │─findLoan()──►│            │            │
  │            │               │◄────────────loan          │            │
  │            │               │─isOverdue()? │            │            │
  │            │               │  [YES]       │            │            │
  │            │               │─computeFine()────────────────────────► │
  │            │               │◄─────────────────────────────────── fine│
  │            │               │─save(Fine)───────────────────────────► │
  │            │               │─updateLoan(RETURNED)────►│            │
  │            │               │─updateBook(AVAILABLE)──────────────►  │
  │            │               │◄──────────────────────────────────── ok│
  │            │◄──Return confirmed           │            │            │
  │◄─show fine summary          │             │            │            │
  │            │               │              │            │            │
```

**Narrative:**
1. Librarian scans/enters the book's loan ID.
2. `LoanService.processReturn()` is called.
3. The loan record is retrieved from the database.
4. The system checks if the return date is past the due date.
5. If overdue, `FineService.computeFine()` calculates the penalty and saves a `Fine` record.
6. The loan status is updated to `RETURNED` and the book status to `AVAILABLE`.
7. A summary (including any fine) is displayed to the librarian.

---

## PART C: State Diagram – Book Object

```
         ┌───────────────────────────────────────────────────────────┐
         │                        BOOK STATES                        │
         └───────────────────────────────────────────────────────────┘

                        [addBook()]
          (Start) ──────────────────► ┌───────────────┐
                                      │  AVAILABLE    │
                                      └───────┬───────┘
                                              │
                              issueBook() /   │    reserveBook()
                              markIssued()    │    markReserved()
                                    ┌─────────┴──────┐
                                    │                │
                             ┌──────▼──────┐  ┌──────▼──────┐
                             │   ISSUED    │  │  RESERVED   │
                             └──────┬──────┘  └──────┬──────┘
                                    │                │
                  processReturn()   │                │ issueBook()
                  markReturned()    │                │ (reservation fulfilled)
                                    │         ┌──────▼──────┐
                                    └────────► │  AVAILABLE  │ ◄──────┐
                                              └──────┬──────┘        │
                                                     │               │
                                        reportLost() │               │ foundAndRestored()
                                                     │               │
                                              ┌──────▼──────┐        │
                                              │    LOST     │ ───────┘
                                              └─────────────┘


State Transitions Summary:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  AVAILABLE  ──[issueBook()]────────────► ISSUED
  AVAILABLE  ──[reserveBook()]──────────► RESERVED
  ISSUED     ──[processReturn()]────────► AVAILABLE
  RESERVED   ──[issueBook()]────────────► ISSUED
  RESERVED   ──[cancelReservation()]────► AVAILABLE
  AVAILABLE  ──[reportLost()]────────────► LOST
  LOST       ──[foundAndRestored()]──────► AVAILABLE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
