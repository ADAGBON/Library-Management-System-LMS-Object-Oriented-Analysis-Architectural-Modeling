# LMS – Object-Oriented Analysis & Class Diagram

---

## 1. Identified Classes

### Book
Represents a physical or digital book in the catalog.

| Attributes           | Type     |
|----------------------|----------|
| bookId               | String   |
| isbn                 | String   |
| title                | String   |
| author               | String   |
| genre                | String   |
| publicationYear      | int      |
| status               | BookStatus (enum) |

| Methods              | Returns  |
|----------------------|----------|
| getDetails()         | String   |
| isAvailable()        | bool     |
| markIssued()         | void     |
| markReturned()       | void     |

---

### Member
Represents a registered library member.

| Attributes           | Type     |
|----------------------|----------|
| memberId             | String   |
| name                 | String   |
| email                | String   |
| phone                | String   |
| registrationDate     | Date     |
| activeLoans          | List\<Loan\> |

| Methods              | Returns  |
|----------------------|----------|
| getActiveLoans()     | List\<Loan\> |
| canBorrow()          | bool     |
| getBorrowHistory()   | List\<Loan\> |

---

### Loan
Represents a single borrowing transaction.

| Attributes           | Type     |
|----------------------|----------|
| loanId               | String   |
| book                 | Book     |
| member               | Member   |
| issueDate            | Date     |
| dueDate              | Date     |
| returnDate           | Date     |
| status               | LoanStatus (enum) |
| fine                 | Fine     |

| Methods              | Returns  |
|----------------------|----------|
| isOverdue()          | bool     |
| getDaysOverdue()     | int      |
| computeFine()        | float    |
| renew()              | void     |

---

### Fine
Represents the overdue penalty on a loan.

| Attributes           | Type     |
|----------------------|----------|
| fineId               | String   |
| loan                 | Loan     |
| amount               | float    |
| isPaid               | bool     |
| calculatedDate       | Date     |

| Methods              | Returns  |
|----------------------|----------|
| markPaid()           | void     |
| getAmount()          | float    |

---

### Librarian
Extends a base User; has elevated privileges.

| Attributes           | Type     |
|----------------------|----------|
| librarianId          | String   |
| name                 | String   |
| email                | String   |

| Methods              | Returns  |
|----------------------|----------|
| addBook(book)        | void     |
| removeBook(bookId)   | void     |
| registerMember(m)    | void     |
| issueBook(m, b)      | Loan     |
| processReturn(loan)  | void     |
| generateReport()     | Report   |

---

### BookStatus (Enum)
```
AVAILABLE | ISSUED | RESERVED | LOST
```

### LoanStatus (Enum)
```
ACTIVE | RETURNED | OVERDUE | RENEWED
```

---

## 2. Class Diagram (UML Text Notation)

```
┌─────────────────────────────┐
│          <<enum>>           │
│         BookStatus          │
├─────────────────────────────┤
│  AVAILABLE                  │
│  ISSUED                     │
│  RESERVED                   │
│  LOST                       │
└─────────────────────────────┘

┌─────────────────────────────┐
│           Book              │
├─────────────────────────────┤
│ - bookId: String            │
│ - isbn: String              │
│ - title: String             │
│ - author: String            │
│ - genre: String             │
│ - publicationYear: int      │
│ - status: BookStatus        │
├─────────────────────────────┤
│ + getDetails(): String      │
│ + isAvailable(): bool       │
│ + markIssued(): void        │
│ + markReturned(): void      │
└─────────────────────────────┘
         ▲  1
         │  (issued in)
         │  *
┌─────────────────────────────┐       ┌─────────────────────────────┐
│           Loan              │ *   1 │          Member             │
├─────────────────────────────┤───────┤─────────────────────────────┤
│ - loanId: String            │       │ - memberId: String          │
│ - book: Book                │       │ - name: String              │
│ - member: Member            │       │ - email: String             │
│ - issueDate: Date           │       │ - phone: String             │
│ - dueDate: Date             │       │ - registrationDate: Date    │
│ - returnDate: Date          │       ├─────────────────────────────┤
│ - status: LoanStatus        │       │ + getActiveLoans(): List    │
│ - fine: Fine                │       │ + canBorrow(): bool         │
├─────────────────────────────┤       │ + getBorrowHistory(): List  │
│ + isOverdue(): bool         │       └─────────────────────────────┘
│ + getDaysOverdue(): int     │
│ + computeFine(): float      │       ┌─────────────────────────────┐
│ + renew(): void             │       │         Librarian           │
└─────────────────────────────┘       ├─────────────────────────────┤
         │ 1                          │ - librarianId: String       │
         │ (may have)                 │ - name: String              │
         │ 0..1                       │ - email: String             │
┌────────▼────────────────────┐       ├─────────────────────────────┤
│           Fine              │       │ + addBook(b): void          │
├─────────────────────────────┤       │ + removeBook(id): void      │
│ - fineId: String            │       │ + registerMember(m): void   │
│ - loan: Loan                │       │ + issueBook(m,b): Loan      │
│ - amount: float             │       │ + processReturn(l): void    │
│ - isPaid: bool              │       │ + generateReport(): Report  │
│ - calculatedDate: Date      │       └─────────────────────────────┘
├─────────────────────────────┤
│ + markPaid(): void          │
│ + getAmount(): float        │
└─────────────────────────────┘
```

---

## 3. Relationships Summary

| From       | To         | Type          | Multiplicity |
|------------|------------|---------------|--------------|
| Loan       | Book       | Association   | Many → One   |
| Loan       | Member     | Association   | Many → One   |
| Loan       | Fine       | Composition   | One → 0..1   |
| Librarian  | Book       | Dependency    | manages      |
| Librarian  | Member     | Dependency    | manages      |
| Librarian  | Loan       | Dependency    | manages      |
