# LMS – System Architecture Design

---

## 1. Architectural Style

**3-Tier Layered Architecture**

The system is divided into three horizontal layers, each with a single responsibility:

```
┌─────────────────────────────────────────────────────────┐
│                   PRESENTATION LAYER                    │
│         (UI – Web / Desktop / CLI Interface)            │
│                                                         │
│   [ Member Portal ]        [ Librarian Dashboard ]      │
│   - Search catalog         - Manage catalog             │
│   - View loans             - Register members           │
│   - Request borrow/return  - Issue / Process returns    │
└──────────────────────────┬──────────────────────────────┘
                           │  (HTTP / function calls)
┌──────────────────────────▼──────────────────────────────┐
│                  BUSINESS LOGIC LAYER                   │
│               (Application / Service Layer)             │
│                                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ BookService  │  │MemberService │  │ LoanService  │  │
│  │              │  │              │  │              │  │
│  │ searchBook() │  │ register()   │  │ issueBook()  │  │
│  │ addBook()    │  │ updateInfo() │  │ returnBook() │  │
│  │ removeBook() │  │ getHistory() │  │ computeFine()│  │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  │
│         │                 │                  │          │
│  ┌──────▼─────────────────▼──────────────────▼───────┐  │
│  │              NotificationService                  │  │
│  │      sendReminder()   /   triggerOverdueAlert()   │  │
│  └───────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────┘
                           │  (Repository / DAO calls)
┌──────────────────────────▼──────────────────────────────┐
│                   DATA ACCESS LAYER                     │
│              (Repositories / ORM / DAO)                 │
│                                                         │
│  ┌─────────────────┐      ┌──────────────────────────┐  │
│  │  BookRepository │      │  LoanRepository          │  │
│  │  findByISBN()   │      │  findActiveByMember()    │  │
│  │  findByTitle()  │      │  save() / update()       │  │
│  └────────┬────────┘      └────────────┬─────────────┘  │
│           │                            │                 │
│  ┌────────┴────────────────────────────┴─────────────┐  │
│  │                MemberRepository                   │  │
│  │          findById()  /  save()  / update()        │  │
│  └───────────────────────┬───────────────────────────┘  │
└─────────────────────────┬┘                              
                          │
┌─────────────────────────▼──────────────────────────────┐
│                      DATABASE                          │
│                  (Relational / SQL)                    │
│                                                        │
│   Tables: Books | Members | Loans | Fines              │
└────────────────────────────────────────────────────────┘
```

---

## 2. Component Descriptions

| Component              | Responsibility                                                    |
|------------------------|-------------------------------------------------------------------|
| Presentation Layer     | Captures user input; renders responses; enforces role-based views |
| BookService            | Catalog CRUD, search logic, availability checks                   |
| MemberService          | Registration, profile management, borrowing limit enforcement     |
| LoanService            | Issue/return workflow, fine computation, renewal logic            |
| NotificationService    | Due-date reminders, overdue alerts (can be async/event-driven)    |
| Repository Layer       | Abstracts all database access; hides SQL from business logic      |
| Database               | Persistent storage for all entities and transactions             |

---

## 3. Component Interaction Flow (High Level)

```
Member clicks "Borrow Book"
        │
        ▼
Presentation Layer validates input
        │
        ▼
LoanService.issueBook(memberId, bookId)
        │
        ├──► BookService.checkAvailability(bookId)   ──► BookRepository.findById()
        │
        ├──► MemberService.checkBorrowLimit(memberId) ──► LoanRepository.countActive()
        │
        ├──► LoanRepository.save(new Loan(...))
        │
        └──► BookRepository.updateStatus(bookId, ISSUED)
                │
                ▼
        Return success → Presentation Layer shows confirmation
```

---

## 4. Technology Stack (Reference)

| Layer            | Example Technologies               |
|------------------|------------------------------------|
| Presentation     | React / HTML+JS / CLI (Python)     |
| Business Logic   | Python / Java / Node.js            |
| Data Access      | SQLAlchemy / Hibernate / Sequelize |
| Database         | PostgreSQL / MySQL / SQLite        |
