# LMS – Data, Functional & Behavioral Models

---

## 1. Data Model (Entity-Relationship)

The data model shows how data is structured and related in the persistence layer.

```
┌──────────────────┐         ┌──────────────────────┐
│      BOOK        │         │       MEMBER         │
├──────────────────┤         ├──────────────────────┤
│ PK book_id       │         │ PK member_id         │
│    isbn          │         │    name              │
│    title         │         │    email             │
│    author        │         │    phone             │
│    genre         │         │    registration_date │
│    pub_year      │         │    is_active         │
│    status        │         └──────────┬───────────┘
└──────┬───────────┘                    │
       │                                │
       │  book_id (FK)    member_id (FK)│
       └──────────┬───────┬────────────-┘
                  │       │
          ┌───────▼───────▼──────────┐
          │          LOAN            │
          ├──────────────────────────┤
          │ PK loan_id               │
          │ FK book_id               │
          │ FK member_id             │
          │    issue_date            │
          │    due_date              │
          │    return_date (NULL if  │
          │    not yet returned)     │
          │    status                │
          └──────────┬───────────────┘
                     │
                     │ loan_id (FK)
                     │
          ┌──────────▼───────────────┐
          │          FINE            │
          ├──────────────────────────┤
          │ PK fine_id               │
          │ FK loan_id               │
          │    amount                │
          │    is_paid               │
          │    calculated_date       │
          └──────────────────────────┘
```

**Key Constraints:**
- A book can appear in many loans over time, but only one loan may be ACTIVE at a time.
- A member may have multiple active loans but no more than 3 simultaneously.
- A fine record only exists when a loan was returned late.

---

## 2. Functional Model (Data Flow)

The functional model shows what the system does — how data flows through processes.

```
                    ┌──────────────────────────────────────────┐
                    │        LIBRARY MANAGEMENT SYSTEM         │
                    └──────────────────────────────────────────┘

  [Member]                                                [Librarian]
     │                                                        │
     │ search request                           add/remove book│
     ▼                                                        ▼
┌──────────┐   book info   ┌───────────────┐   catalog data  ┌──────────────┐
│  Search  │◄─────────────►│  Book Catalog │◄────────────────│ Catalog Mgmt │
│  Engine  │               │  (data store) │                 │              │
└──────────┘               └───────┬───────┘                 └──────────────┘
     │                             │
     │ available book              │
     ▼                             │
┌──────────┐   borrow request      │
│ Borrow   │◄──────────────────────┘
│ Process  │
│          │──────────────────────────────────────────────────────────┐
│ 1. Check │                                                          │
│    avail │                                                          ▼
│ 2. Check │                                              ┌───────────────────┐
│    limit │                                              │   Loan Records    │
│ 3. Create│──────────────────────────────────────────────│   (data store)    │
│    Loan  │                                              └───────────────────┘
└──────────┘                                                          │
                                                                      │ loan data
                                                                      ▼
                                                         ┌────────────────────┐
  [Member returns book]                                  │  Return Process    │
     │                                                   │                   │
     └──────────────────────────────────────────────────►│ 1. Lookup loan    │
                                                         │ 2. Compute fine   │──► [Fine Store]
                                                         │ 3. Update book    │──► [Book Catalog]
                                                         │ 4. Close loan     │──► [Loan Records]
                                                         └────────────────────┘
                                                                      │
                                                                      ▼
                                                           ┌──────────────────┐
                                                           │  Notification    │
                                                           │  Engine          │──► [Member Email]
                                                           └──────────────────┘
```

**Processes Identified:**
| Process            | Input                    | Output                        |
|--------------------|--------------------------|-------------------------------|
| Search Engine      | Search query             | List of matching books        |
| Borrow Process     | Member ID, Book ID       | Loan record + updated status  |
| Return Process     | Loan ID                  | Updated loan, fine record     |
| Fine Computation   | Due date, Return date    | Fine amount                   |
| Notification Engine| Loan records near due    | Email/alert to member         |

---

## 3. Behavioral Model (Activity Diagram – Borrow Flow)

The behavioral model shows how the system behaves over time in response to events.

```
      [Member requests to borrow a book]
                   │
                   ▼
          ┌────────────────┐
          │  Search Catalog│
          └────────┬───────┘
                   │
                   ▼
           ┌──────────────┐
           │ Book found?  │──── NO ──►  Show "Not Found" message  [END]
           └──────┬───────┘
                  │ YES
                  ▼
           ┌──────────────┐
           │  Available?  │──── NO ──►  Show "Currently Issued"   [END]
           └──────┬───────┘
                  │ YES
                  ▼
           ┌──────────────────────┐
           │ Member borrow limit  │
           │    reached? (≥3)     │──── YES ──►  Show "Limit Reached"  [END]
           └──────┬───────────────┘
                  │ NO
                  ▼
           ┌─────────────────────┐
           │ Create Loan Record  │
           │ Set Due Date (+14d) │
           └──────┬──────────────┘
                  │
                  ▼
           ┌─────────────────────┐
           │ Update Book Status  │
           │    → ISSUED         │
           └──────┬──────────────┘
                  │
                  ▼
           ┌─────────────────────┐
           │ Confirm to Member   │
           │ (show due date)     │
           └─────────────────────┘
                  │
                 [END]
```

**Behavioral Model – Return Flow:**

```
     [Librarian processes a return]
                  │
                  ▼
         ┌──────────────────┐
         │ Look up Loan by  │
         │ loan ID / book ID│
         └──────┬───────────┘
                │
                ▼
        ┌───────────────┐
        │  Loan found?  │──── NO ──►  Show "Loan Not Found"  [END]
        └──────┬────────┘
               │ YES
               ▼
        ┌───────────────┐
        │  Is Overdue?  │──── NO ──────────────────────────────────┐
        └──────┬────────┘                                          │
               │ YES                                               │
               ▼                                            ┌──────▼──────────────┐
        ┌────────────────────┐                              │ Mark Loan RETURNED   │
        │ Compute Fine       │                              │ Mark Book AVAILABLE  │
        │ (days × daily rate)│                              │ No fine created      │
        └──────┬─────────────┘                              └──────┬───────────────┘
               │                                                   │
               ▼                                                   │
        ┌────────────────────┐                                     │
        │ Save Fine Record   │                                     │
        │ Link to Loan       │                                     │
        └──────┬─────────────┘                                     │
               │                                                   │
               ▼                                                   │
        ┌────────────────────┐                                     │
        │ Mark Loan RETURNED │                                     │
        │ Mark Book AVAILABLE│                                     │
        └──────┬─────────────┘                                     │
               │                                                   │
               └──────────────────────┬────────────────────────────┘
                                      │
                                      ▼
                            ┌──────────────────────┐
                            │ Show return summary  │
                            │ (+ fine if any)      │
                            └──────────────────────┘
                                      │
                                    [END]
```
