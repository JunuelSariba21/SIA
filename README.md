# Project Status — [MARCH 31, 2026]

## Accomplished Features
- Built **two independent systems**:
  - **Student Information System (SIS)**
  - **Library Management System (LMS)**
- Implemented **API integration** where LMS validates student records from SIS before borrowing
- Added **full CRUD operations** for both systems
- Created **modern dashboard UI** with sidebar navigation
- Added **separate menu pages**:
  - Dashboard
  - Books
  - Borrow
  - Return
- Implemented **search functionality** for books, borrow records, and return records
- Added **custom modal popups** for update and delete actions
- Implemented **borrow and return workflow**
- Added **status badges** for book availability and borrow status
- Added **login system** for both LMS and SIS
- Added **dashboard analytics cards**:
  - Total Books
  - Available Books
  - Borrowed Books
- Connected LMS frontend to Flask backend APIs

## In Progress
- Adding **overdue book tracking**
- Implementing **fine/penalty system**
- Creating **printable reports**
- Improving **dashboard analytics with charts**
- Enhancing **mobile responsiveness**
- Adding **pagination for tables**

## Known Bugs
- BUG-01: Search in Return module only filters by `student_id`; needs book title support
- BUG-02: Borrow date and due date currently accept plain text instead of date picker
- BUG-03: Sidebar active menu highlighting is not yet implemented
