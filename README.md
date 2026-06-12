# Library Management System (LMS)
### Object-Oriented Analysis & Architectural Modeling

A complete OOA (Object-Oriented Analysis) project that designs and models a simplified Library Management System — covering requirement analysis, system architecture, UML diagrams, and a working Python implementation.

---

## Project Overview

This project does not build a full production system. It focuses on **analysis and modeling** — the thought process that happens before writing code. The goal is to understand the problem domain, identify the right abstractions, and design a system that is structured, maintainable, and clear.

The system manages:
- A catalog of books
- Registered library members
- Borrowing and returning transactions
- Overdue fine computation

---

## Project Structure

```
LMS – Object-Oriented Analysis & Architectural Modeling/
│
├── 01_requirement_analysis.md          # Actors, use cases, functional requirements
├── 02_system_architecture.md           # 3-tier architecture design + diagrams
├── 03_oo_analysis_class_diagram.md     # Class identification, attributes, UML diagram
├── 04_use_case_and_sequence_diagrams.md # Use case, sequence, and state diagrams
├── 05_data_functional_behavioral_models.md # ER model, DFD, activity diagrams
├── 06_abstraction_to_implementation.py # Working Python code — classes + demo
└── README.md
```

---

## File Descriptions

### 01 — Requirement Analysis
Identifies the system's stakeholders and what they need.

- **Actors:** Member, Librarian, System
- **13 Use Cases** covering search, borrow, return, fine handling, reporting, and notifications
- Functional rules: 3-book borrow limit, 14-day loan period, daily fine rate
- Non-functional requirements: response time, persistence, role-based access

### 02 — System Architecture
Designs the high-level structure of the system using a **3-Tier Layered Architecture**.

```
Presentation Layer  →  Business Logic Layer  →  Data Access Layer  →  Database
```

- Each layer has a single responsibility
- Services: `BookService`, `MemberService`, `LoanService`, `NotificationService`
- Includes a step-by-step component interaction flow for the "Borrow Book" scenario

### 03 — OO Analysis & Class Diagram
Translates use cases into an object model.

| Class      | Responsibility                                      |
|------------|-----------------------------------------------------|
| `Book`     | Represents a catalog item; manages its own status   |
| `Member`   | Tracks a borrower's identity and active loans       |
| `Loan`     | Records a single borrow transaction                 |
| `Fine`     | Represents an overdue penalty linked to a loan      |
| `Librarian`| Manages catalog, members, and loan operations       |

Includes a full UML class diagram showing relationships, multiplicities, and method signatures.

### 04 — Use Case & Sequence Diagrams
Visualizes system behavior from two perspectives.

**Use Case Diagrams** — what actors can do:
- Member: search, borrow, return, renew, view history
- Librarian: manage catalog, register members, issue/return books, generate reports

**Sequence Diagrams** — how the system handles two key flows:
1. **Borrow Book** — member search → availability check → limit check → loan creation
2. **Return Book** — loan lookup → overdue check → fine computation → status updates

**State Diagram — Book Object:**
```
AVAILABLE → ISSUED → AVAILABLE
AVAILABLE → RESERVED → ISSUED
AVAILABLE → LOST → AVAILABLE
```

### 05 — Data, Functional & Behavioral Models
Three complementary views of the system:

| Model Type    | Question it Answers                          | Artifact              |
|---------------|----------------------------------------------|-----------------------|
| Data Model    | How is information structured?               | ER Diagram            |
| Functional    | What does the system do to data?             | Data Flow Diagram     |
| Behavioral    | How does the system respond over time?       | Activity Diagrams     |

### 06 — Abstraction to Implementation (Python)
A runnable Python file that bridges the OOA models to real code.

**Classes implemented:**
- `BookStatus`, `LoanStatus` (Enums)
- `Book`, `Member`, `Loan`, `Fine`, `Librarian`
- `LoanService` — orchestrates borrow/return workflows

**Run it:**
```bash
python 06_abstraction_to_implementation.py
```

**Expected output:**
```
[CATALOG] Added: [B001] 'To Kill a Mockingbird' by Harper Lee (1960)
[CATALOG] Added: [B002] '1984' by George Orwell (1949)
[MEMBER] Registered: Member(M001, John Doe)

--- Search ---
  [B002] '1984' by George Orwell (1949) - Status: available

--- Issue ---
[ISSUED] Loan(LOAN-0001: '1984' -> John Doe, due 2026-06-26)

--- Member Status ---
  Active loans: [Loan(LOAN-0001: '1984' -> John Doe, due 2026-06-26)]
  Can borrow more: True

--- Return ---
[RETURNED - ON TIME] 1984

--- Overdue Report ---
  No overdue loans.
```

---

## Key OOA Principles Applied

**Encapsulation** — Internal state (e.g., `Member._loans`) is private. All changes go through defined methods like `mark_issued()` and `process_return()`.

**Single Responsibility** — Each class has one job. `LoanService` owns workflow logic. `Book` owns its own status. `Fine` owns payment tracking.

**Separation of Concerns** — The architecture splits UI, business logic, and data access into distinct layers that don't bleed into each other.

**State Modeling** — `BookStatus` and `LoanStatus` enums prevent invalid states and make transitions explicit and traceable.

---

## Diagrams at a Glance

All diagrams are text-based (ASCII/UML notation) and embedded directly in the Markdown files — no external tools required to read them. For presentation purposes, they can be recreated in:
- [draw.io](https://draw.io)
- [Lucidchart](https://lucidchart.com)
- [PlantUML](https://plantuml.com)

---

## Requirements

- Python 3.8+
- No external libraries — uses only the standard library (`datetime`, `enum`, `typing`)

---

## Author

**Law_Adagbon**  
GoMyCode — Low Level Design Module  
Date: June 2026
