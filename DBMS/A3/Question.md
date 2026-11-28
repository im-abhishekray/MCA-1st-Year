# Assignment 3: Library Management System

## Official Question & Schema (from DBMS_Lab_Assignments_3_4_5_MCA.pdf)

ASSIGNMENT NO. 3
Database for Library Management System
Reference: Lab Manual, Page 6
Aim: To create a structured and efficient database schema that organizes books, members and issue-return transactions and supports accurate retrieval, modification and maintenance.

### Problem Statement:
Design and implement a Library Management System that stores information about books, authors, categories, members and book issue-return transactions. The system should track overdue books, calculate fines and generate administrative reports.

### Schema:
1. `CATEGORY (CATEGORY_ID INTEGER PRIMARY KEY, CATEGORY_NAME TEXT UNIQUE)`
2. `AUTHOR (AUTHOR_ID INTEGER PRIMARY KEY, AUTHOR_NAME TEXT NOT NULL)`
3. `BOOK (BOOK_ID INTEGER PRIMARY KEY, BOOK_TITLE TEXT NOT NULL, CATEGORY_ID INTEGER, FOREIGN KEY (CATEGORY_ID) REFERENCES CATEGORY(CATEGORY_ID))`
4. `BOOK_AUTHOR (BOOK_ID INTEGER, AUTHOR_ID INTEGER, PRIMARY KEY (BOOK_ID, AUTHOR_ID), FOREIGN KEY (BOOK_ID) REFERENCES BOOK(BOOK_ID), FOREIGN KEY (AUTHOR_ID) REFERENCES AUTHOR(AUTHOR_ID))`
5. `MEMBER (MEMBER_ID INTEGER PRIMARY KEY, MEMBER_NAME TEXT NOT NULL, EMAIL TEXT UNIQUE, PHONE TEXT, JOIN_DATE TEXT)`
6. `ISSUE (ISSUE_ID INTEGER PRIMARY KEY, BOOK_ID INTEGER, MEMBER_ID INTEGER, ISSUE_DATE TEXT, DUE_DATE TEXT, RETURN_DATE TEXT, FINE_AMOUNT REAL DEFAULT 0, FINE_PAID_DATE TEXT, FOREIGN KEY (BOOK_ID) REFERENCES BOOK(BOOK_ID), FOREIGN KEY (MEMBER_ID) REFERENCES MEMBER(MEMBER_ID))`

### Queries:
1. Write a SQL query to find the top 5 books that have been issued the maximum number of times, along with their issue count.
2. Find members who have registered in the library but never issued any book.
3. Write a query to calculate the total fine collected for each month in a given year and display the result in chronological order.
4. Find the books that are currently issued and have crossed their due date by more than 15 days.
5. Write a SQL query to identify members who have issued books from at least three different categories.
6. Display the names of authors whose books have never been issued by any member.
7. Write a query to find members who have issued all books available in a particular category.
8. Calculate the average number of days books are kept before return, category-wise.
9. Write a SQL query to detect books that have been reissued by the same member more than once.
10. Display the member details and total fine amount for members whose total fine exceeds the average fine of all members.
