# LMS – Requirement Analysis

---

## 1. System Purpose

A Library Management System (LMS) automates the tracking of books, library members, and borrowing/returning transactions. It replaces manual record-keeping and enforces lending rules.

---

## 2. Actors

| Actor         | Role                                                                 |
|---------------|----------------------------------------------------------------------|
| **Librarian** | Manages the catalog, registers members, issues/returns books, enforces fines |
| **Member**    | Searches the catalog, borrows and returns books, views their history |
| **System**    | Sends notifications (due-date reminders, overdue alerts), computes fines |

---

## 3. Key Use Cases

### Member Use Cases
| ID   | Use Case             | Description                                          |
|------|----------------------|------------------------------------------------------|
| UC01 | Search Book          | Member searches catalog by title, author, or ISBN    |
| UC02 | Borrow Book          | Member requests to borrow an available book          |
| UC03 | Return Book          | Member returns a borrowed book                       |
| UC04 | View Borrowing History | Member views past and active loans                 |
| UC05 | Renew Book           | Member extends the due date of a current loan        |

### Librarian Use Cases
| ID   | Use Case             | Description                                          |
|------|----------------------|------------------------------------------------------|
| UC06 | Add Book             | Librarian adds a new book to the catalog             |
| UC07 | Remove Book          | Librarian removes a book from the catalog            |
| UC08 | Register Member      | Librarian creates a new member account               |
| UC09 | Issue Book           | Librarian records a book being issued to a member    |
| UC10 | Process Return       | Librarian processes a returned book and computes fine|
| UC11 | Generate Report      | Librarian generates overdue or inventory reports     |

### System Use Cases
| ID   | Use Case             | Description                                          |
|------|----------------------|------------------------------------------------------|
| UC12 | Send Reminder        | System notifies member of approaching due date       |
| UC13 | Apply Fine           | System calculates and records overdue fine           |

---

## 4. Functional Requirements

- FR01: The system must allow searching books by title, author, or ISBN.
- FR02: A member may borrow a maximum of 3 books at a time.
- FR03: The standard loan period is 14 days.
- FR04: Overdue fines accrue at a fixed daily rate.
- FR05: Only available (not currently issued) books can be borrowed.
- FR06: The system must maintain a complete transaction history per member.

## 5. Non-Functional Requirements

- NFR01: The UI must respond within 2 seconds for search queries.
- NFR02: Data must persist across sessions (database-backed).
- NFR03: Role-based access control (librarian vs. member views).
