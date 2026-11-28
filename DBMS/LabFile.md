# BRAINWARE UNIVERSITY
### Department of Computational Sciences & Applications
### Master of Computer Applications (MCA) – 1st Semester
---
## SUBJECT: Database Management System Lab (MCA17404)
## LAB FILE / ASSIGNMENT COPY

---

# FRONT PAGE FORMAT
```text
========================================================================================
                               BRAINWARE UNIVERSITY
                      DEPARTMENT OF COMPUTATIONAL SCIENCES & CSS
                                    KOLKATA
                                      
                         LABORATORY ASSIGNMENT COPY
                 Course: Database Management System Lab (MCA17404)
                                 Academic Session: 2026-27

Name of Student : _________________________________
Roll Number     : _________________________________
Registration No : _________________________________
Semester        : MCA 1st Semester
Faculty In-Charge: Mr. Pranabesh Sengupta (Assistant Professor & CSS)
========================================================================================
```

---

# INDEX PAGE FORMAT
| Sl. No. | Assignment No. | Title / Problem Description | Date of Submission | Signature |
|:---:|:---:|---|:---:|:---:|
| 1 | Assignment 1 | Student Database (Table creation, DDL & 24 Basic/Advanced Queries) | | |
| 2 | Assignment 2 | Cricket Tournament Database (Constraints, Multi-table Joins & Subqueries) | | |
| 3 | Assignment 3 | Library Management System (Schema, Multi-table Joins, Aggregation & Nested Queries) | | |
| 4 | Assignment 4 | Banking System (DDL Constraints, Transactions, ACID Controls & Views) | | |
| 5 | Assignment 5 | PL/SQL Programming (Anonymous Block Factorial & Stored Procedure for Salary Increment) | | |
| 3 | Assignment 3 | Library Management System (Schema, Multi-table Joins, Aggregation & Nested Queries) | | |
| 4 | Assignment 4 | Banking System (DDL Constraints, Transactions, ACID Controls & Views) | | |
| 5 | Assignment 5 | PL/SQL Programming (Anonymous Block Factorial & Stored Procedure for Salary Increment) | | |

---

# ASSIGNMENT NO. 1: Database for Student

## 1. Schema & Table Creation
### a) Problem Definition:
Create relational database tables `STUD_MEMBER` and `DEPARTMENT` without enforcing foreign key integrity initially. Insert sample student and department data.

### b) Algorithm / Approach:
1. Define table `DEPARTMENT` with columns `Dept_id`, `Dept_name`, and `Dept_loc`.
2. Define table `STUD_MEMBER` with columns `Roll_no`, `Name`, `Dept_id`, `Semester`, `Contact_no`, and `Gender`.
3. Insert 5 department records and 11 student records as specified in the lab manual.

### c) Program (SQL DDL):
```sql
CREATE TABLE DEPARTMENT (
    Dept_id    INTEGER PRIMARY KEY,
    Dept_name  TEXT,
    Dept_loc   TEXT
);

CREATE TABLE STUD_MEMBER (
    Roll_no     TEXT PRIMARY KEY,
    Name        TEXT NOT NULL,
    Dept_id     INTEGER,
    Semester    INTEGER,
    Contact_no  TEXT,
    Gender      TEXT NOT NULL,
    FOREIGN KEY (Dept_id) REFERENCES DEPARTMENT(Dept_id)
);
```

### d) Output:
Tables created and 11 records inserted successfully.

---

## 2. Queries (1 to 24)

### Query 1: Display all records from STUDENT table
- **Problem Definition:** Write a SQL query to display all records from the STUDENT table.
- **Algorithm:** Select all columns (`*`) from table `STUD_MEMBER`.
- **SQL Code:** `SELECT * FROM STUD_MEMBER;`
- **Output:**
  | Roll_no | Name | Dept_id | Semester | Contact_no | Gender |
  |---|---|---|---|---|---|
  | BWU/BIT/19/01 | Ankur Das | 1 | 1 | 271210011 | M |
  | BWU/BIT/19/02 | Kamal Saha | 1 | 1 | 2321222211 | M |
  | BWU/BIT/19/03 | Ankita Banerjee | 1 | 1 | 1121213311 | F |
  | BWU/BEE/19/01 | Kamal Nandy | 2 | 3 | 1231233344 | F |
  | BWU/BCE/19/08 | Amit Saha | 3 | 3 | 4536677667 | M |
  | BWU/BEE/19/014 | Avijit Ghosh | 2 | 1 | 3232327643 | M |
  | BWU/BEE/19/09 | Ganesh Sill | 2 | 3 | 1242447644 | M |
  | BWU/BCE/19/05 | Sheta Thakur | 3 | 1 | 6463426789 | F |
  | BWU/BCE/19/012 | Puja Patra | 3 | 3 | 3286562345 | F |
  | BWU/BEE/19/015 | Kamal Halder | 2 | 3 | 2574225678 | F |
  | BWU/BME/19/06 | Kiran das | 5 | 1 | 7541242345 | F |

---

### Query 2: Display Roll_no, Name, and Gender of all students
- **Problem Definition:** Display Roll_no, Name, and Gender of all students.
- **Algorithm:** Project specific attributes `Roll_no`, `Name`, `Gender` from `STUD_MEMBER`.
- **SQL Code:** `SELECT Roll_no, Name, Gender FROM STUD_MEMBER;`
- **Output:** List of 11 students with Roll_no, Name, and Gender.

---

### Query 3: List all students who belong to Department ID = 2
- **Problem Definition:** List all students who belong to Department ID = 2.
- **Algorithm:** Filter rows from `STUD_MEMBER` where `Dept_id = 2`.
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Dept_id = 2;`
- **Output:** 4 records displayed (Kamal Nandy, Avijit Ghosh, Ganesh Sill, Kamal Halder).

---

### Query 4: Display details of students studying in Semester 1
- **Problem Definition:** Display details of students studying in Semester 1.
- **Algorithm:** Apply condition `WHERE Semester = 1` on `STUD_MEMBER`.
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Semester = 1;`
- **Output:** 6 students displayed (Ankur Das, Kamal Saha, Ankita Banerjee, Avijit Ghosh, Sheta Thakur, Kiran das).

---

### Query 5: Show names of all female students
- **Problem Definition:** Show names of all female students.
- **Algorithm:** Select `Name` with condition `Gender = 'F'`.
- **SQL Code:** `SELECT Name FROM STUD_MEMBER WHERE Gender = 'F';`
- **Output:** Ankita Banerjee, Kamal Nandy, Sheta Thakur, Puja Patra, Kamal Halder, Kiran das.

---

### Query 6: Display students whose Gender is Male
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Gender = 'M';`
- **Output:** 5 male student records displayed.

---

### Query 7: Find students whose Department ID is 3
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Dept_id = 3;`
- **Output:** Amit Saha, Sheta Thakur, Puja Patra.

---

### Query 8: Display Roll_no and Contact_no of all students
- **SQL Code:** `SELECT Roll_no, Contact_no FROM STUD_MEMBER;`
- **Output:** 11 records containing Roll_no and Contact_no.

---

### Query 9: Students of Semester 3 and Department ID = 2
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Semester = 3 AND Dept_id = 2;`
- **Output:** Kamal Nandy, Ganesh Sill, Kamal Halder.

---

### Query 10: List students whose Department ID is not 1
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Dept_id != 1;`
- **Output:** 8 students displayed whose department is not 1.

---

### Query 11: Display students whose Contact_no starts with '12'
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Contact_no LIKE '12%';`
- **Output:** Kamal Nandy (1231233344), Ganesh Sill (1242447644).

---

### Query 12: Show students ordered by Name in ascending order
- **SQL Code:** `SELECT * FROM STUD_MEMBER ORDER BY Name ASC;`
- **Output:** Records sorted alphabetically from Amit Saha to Sheta Thakur.

---

### Query 13: Display students ordered by Semester in descending order
- **SQL Code:** `SELECT * FROM STUD_MEMBER ORDER BY Semester DESC;`
- **Output:** Semester 3 students followed by Semester 1 students.

---

### Query 14: Female students studying in Semester 3
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Gender = 'F' AND Semester = 3;`
- **Output:** Kamal Nandy, Puja Patra, Kamal Halder.

---

### Query 15: Students whose Name contains the word 'Kamal'
- **SQL Code:** `SELECT * FROM STUD_MEMBER WHERE Name LIKE '%Kamal%';`
- **Output:** Kamal Saha, Kamal Nandy, Kamal Halder.

---

### Query 16: Count total number of students
- **SQL Code:** `SELECT COUNT(*) AS Total_Students FROM STUD_MEMBER;`
- **Output:** `Total_Students = 11`.

---

### Query 17: Number of students in each department
- **SQL Code:** `SELECT Dept_id, COUNT(*) AS Student_Count FROM STUD_MEMBER GROUP BY Dept_id;`
- **Output:**
  | Dept_id | Student_Count |
  |---|---|
  | 1 | 3 |
  | 2 | 4 |
  | 3 | 3 |
  | 5 | 1 |

---

### Query 18: Count male and female students separately
- **SQL Code:** `SELECT Gender, COUNT(*) AS Student_Count FROM STUD_MEMBER GROUP BY Gender;`
- **Output:** F: 6, M: 5.

---

### Query 19: Department ID and total students where student count > 2
- **SQL Code:** `SELECT Dept_id, COUNT(*) AS Student_Count FROM STUD_MEMBER GROUP BY Dept_id HAVING COUNT(*) > 2;`
- **Output:** Dept 1 (3), Dept 2 (4), Dept 3 (3).

---

### Query 20: Number of students in each semester, sorted by semester number
- **SQL Code:** `SELECT Semester, COUNT(*) AS Student_Count FROM STUD_MEMBER GROUP BY Semester ORDER BY Semester ASC;`
- **Output:** Semester 1: 6, Semester 3: 5.

---

### Query 21: Student Name, Department Name, and Department Location
- **SQL Code:** `SELECT S.Name, D.Dept_name, D.Dept_loc FROM STUD_MEMBER S JOIN DEPARTMENT D ON S.Dept_id = D.Dept_id;`
- **Output:** 11 rows showing Student Name with corresponding Department Name and Location.

---

### Query 22: Roll_no, Name, Dept_Name of Electrical department students
- **SQL Code:** `SELECT S.Roll_no, S.Name, D.Dept_name FROM STUD_MEMBER S JOIN DEPARTMENT D ON S.Dept_id = D.Dept_id WHERE D.Dept_name = 'Electrical';`
- **Output:** 4 records displayed for Electrical students.

---

### Query 23: Total students in each department with Department Name
- **SQL Code:** `SELECT D.Dept_name, COUNT(S.Roll_no) AS Student_Count FROM DEPARTMENT D LEFT JOIN STUD_MEMBER S ON D.Dept_id = S.Dept_id GROUP BY D.Dept_id, D.Dept_name;`
- **Output:**
  - Information technology: 3
  - Electrical: 4
  - Civil: 3
  - Mechanical: 0
  - Electronics: 1

---

### Query 24: Name, Gender, Dept_name, Dept_loc of female students in Barasat
- **SQL Code:** `SELECT S.Name, S.Gender, D.Dept_name, D.Dept_loc FROM STUD_MEMBER S JOIN DEPARTMENT D ON S.Dept_id = D.Dept_id WHERE S.Gender = 'F' AND D.Dept_loc = 'Barasat';`
- **Output:** Kamal Nandy, Sheta Thakur, Puja Patra, Kamal Halder, Kiran das.

---

# ASSIGNMENT NO. 2: Database for Cricket Tournament

## 1. Schema Definition
### a) Problem Definition:
Create tables `Match`, `Player`, `Bowling`, and `Batting` with appropriate primary and foreign key constraints.

### b) SQL Schema Code:
```sql
CREATE TABLE Match (
    Match_Id   INTEGER PRIMARY KEY,
    Team1      TEXT,
    Team2      TEXT,
    Ground     TEXT,
    Play_Date  TEXT,
    Winner     TEXT
);

CREATE TABLE Player (
    Player_Id  INTEGER PRIMARY KEY,
    Lname      TEXT,
    Fname      TEXT,
    Country    TEXT,
    Yborn      INTEGER,
    Bplace     TEXT,
    Ftest      INTEGER
);

CREATE TABLE Bowling (
    Match_Id   INTEGER,
    Player_Id  INTEGER,
    Novers     REAL,
    Maidens    INTEGER,
    Nrun_rcv   INTEGER,
    Nwickets   INTEGER,
    PRIMARY KEY (Match_Id, Player_Id),
    FOREIGN KEY (Match_Id) REFERENCES Match(Match_Id),
    FOREIGN KEY (Player_Id) REFERENCES Player(Player_Id)
);

CREATE TABLE Batting (
    Match_Id   INTEGER,
    Player_Id  INTEGER,
    Nrun_sc    INTEGER,
    PRIMARY KEY (Match_Id, Player_Id),
    FOREIGN KEY (Match_Id) REFERENCES Match(Match_Id),
    FOREIGN KEY (Player_Id) REFERENCES Player(Player_Id)
);
```

---

## 2. Queries

### Q1(a): Grounds where players starting with 'S' have batted
- **SQL Code:** `SELECT DISTINCT M.Ground FROM Match M JOIN Batting B ON M.Match_Id = B.Match_Id JOIN Player P  ON B.Player_Id = P.Player_Id WHERE P.Fname LIKE 'S%';`
- **Output:** Adeliaide, Sydney, Brisbane, Colombo.

### Q1(b): IDs of players who bowled in match 2576 but did NOT bat
- **SQL Code:** `SELECT B.Player_Id FROM Bowling B WHERE B.Match_Id = 2576 AND NOT EXISTS ( SELECT 1 FROM Batting BT WHERE BT.Match_Id = B.Match_Id AND BT.Player_Id = B.Player_Id );`
- **Output:** Player_Id = 59001 (Chaminda Vass).

### Q1(c): Batting average of each Indian player
- **SQL Code:** `SELECT P.Player_Id, P.Fname, P.Lname, ROUND(AVG(B.Nrun_sc), 2) AS Batting_Average FROM Player P JOIN Batting B ON P.Player_Id = B.Player_Id WHERE P.Country = 'India' GROUP BY P.Player_Id, P.Fname, P.Lname;`
- **Output:**
  - Sachin Tendulkar (49001): 48.0
  - Rahul Dravid (49002): 72.0

### Q1(d): Player who bowled highest overs and the ground
- **SQL Code:** `SELECT P.Fname, P.Lname, B.Novers, M.Ground FROM Player P JOIN Bowling B ON P.Player_Id = B.Player_Id JOIN Match M   ON B.Match_Id = M.Match_Id WHERE B.Novers = (SELECT MAX(Novers) FROM Bowling);`
- **Output:** Brett Lee (10.0 overs) at Sydney.

### Q2(a): Total runs scored by player who played First Test in 1991
- **SQL Code:** `SELECT P.Player_Id, P.Fname, P.Lname, SUM(B.Nrun_sc) AS Total_Runs FROM Player P JOIN Batting B ON P.Player_Id = B.Player_Id WHERE P.Ftest = 1991 GROUP BY P.Player_Id, P.Fname, P.Lname;`
- **Output:** Sanath Jayasuriya (59002) - Total_Runs = 116.

### Q2(b): Name and wickets of youngest player
- **SQL Code:** `SELECT P.Player_Id, P.Fname, P.Lname, P.Yborn, COALESCE(SUM(B.Nwickets), 0) AS Total_Wickets FROM Player P LEFT JOIN Bowling B ON P.Player_Id = B.Player_Id WHERE P.Yborn = (SELECT MAX(Yborn) FROM Player) GROUP BY P.Player_Id, P.Fname, P.Lname, P.Yborn;`
- **Output:** Brett Lee (Born 1976), Total_Wickets = 3.

### Q2(c): Players who batted in only one match
- **SQL Code:** `SELECT P.Player_Id, P.Fname, P.Lname FROM Player P JOIN Batting B ON P.Player_Id = B.Player_Id GROUP BY P.Player_Id, P.Fname, P.Lname HAVING COUNT(DISTINCT B.Match_Id) = 1;`
- **Output:** Rahul Dravid, Chaminda Vass, Andrew Symonds.

### Q2(d): Highest wickets in a single match and the ground
- **SQL Code:** `SELECT P.Player_Id, P.Fname, P.Lname, B.Nwickets, M.Ground FROM Player P JOIN Bowling B ON P.Player_Id = B.Player_Id JOIN Match M   ON B.Match_Id = M.Match_Id WHERE B.Nwickets = (SELECT MAX(Nwickets) FROM Bowling);`
- **Output:** Chaminda Vass (5 Wickets) at Brisbane.

### Q3(a): Ground where Sachin Tendulkar scored highest run
- **SQL Code:** `SELECT M.Ground, B.Nrun_sc AS Highest_Runs FROM Batting B JOIN Player P ON B.Player_Id = P.Player_Id JOIN Match M  ON B.Match_Id = M.Match_Id WHERE P.Fname = 'Sachin' AND P.Lname = 'Tendulkar' ORDER BY B.Nrun_sc DESC LIMIT 1;`
- **Output:** Sydney (60 runs).

### Q3(b): Srilankan bowler with at least 2 maiden overs
- **SQL Code:** `SELECT DISTINCT P.Fname, P.Lname FROM Player P JOIN Bowling B ON P.Player_Id = B.Player_Id WHERE P.Country = 'Srilanka' AND B.Maidens >= 2;`
- **Output:** Chaminda Vass.

### Q3(c): Wickets of player whose birthplace is Mattumagala
- **SQL Code:** `SELECT P.Fname, P.Lname, COALESCE(SUM(B.Nwickets), 0) AS Total_Wickets FROM Player P LEFT JOIN Bowling B ON P.Player_Id = B.Player_Id WHERE P.Bplace = 'Mattumagala' GROUP BY P.Player_Id, P.Fname, P.Lname;`
- **Output:** Chaminda Vass - Total_Wickets = 6.

### Q3(d): Names of players who played in more than one match
- **SQL Code:** `SELECT P.Player_Id, P.Fname, P.Lname FROM Player P JOIN ( SELECT Player_Id, Match_Id FROM Batting UNION SELECT Player_Id, Match_Id FROM Bowling ) T ON P.Player_Id = T.Player_Id GROUP BY P.Player_Id, P.Fname, P.Lname HAVING COUNT(DISTINCT T.Match_Id) > 1;`
- **Output:** Sachin Tendulkar, Rahul Dravid, Chaminda Vass, Sanath Jayasuriya.

# ASSIGNMENT NO. 3: Database for Library Management System

## 1. Schema & Table Creation
### Problem Definition:
Design and implement a relational database schema for a Library Management System comprising `CATEGORY`, `AUTHOR`, `BOOK`, `BOOK_AUTHOR`, `MEMBER`, and `ISSUE` tables with primary keys, foreign keys, unique constraints, and check constraints.

### Algorithm / Approach:
1. Create `CATEGORY` and `AUTHOR` lookup tables.
2. Create `BOOK` table with a foreign key referencing `CATEGORY(CATEGORY_ID)`.
3. Create `BOOK_AUTHOR` junction table with composite primary key `(BOOK_ID, AUTHOR_ID)`.
4. Create `MEMBER` table with unique constraint on `EMAIL`.
5. Create `ISSUE` transaction table with foreign keys referencing `BOOK` and `MEMBER`, including check constraint `FINE_AMOUNT >= 0`.
6. Insert sample records into all tables to support transactional queries.

### Program (SQL DDL):
```sql
CREATE TABLE CATEGORY (
    CATEGORY_ID NUMBER(5) PRIMARY KEY,
    CATEGORY_NAME VARCHAR2(50) UNIQUE
);

CREATE TABLE AUTHOR (
    AUTHOR_ID NUMBER(5) PRIMARY KEY,
    AUTHOR_NAME VARCHAR2(100) NOT NULL
);

CREATE TABLE BOOK (
    BOOK_ID NUMBER(5) PRIMARY KEY,
    BOOK_TITLE VARCHAR2(100) NOT NULL,
    CATEGORY_ID NUMBER(5),
    FOREIGN KEY (CATEGORY_ID) REFERENCES CATEGORY(CATEGORY_ID)
);

CREATE TABLE BOOK_AUTHOR (
    BOOK_ID NUMBER(5),
    AUTHOR_ID NUMBER(5),
    PRIMARY KEY (BOOK_ID, AUTHOR_ID),
    FOREIGN KEY (BOOK_ID) REFERENCES BOOK(BOOK_ID),
    FOREIGN KEY (AUTHOR_ID) REFERENCES AUTHOR(AUTHOR_ID)
);

CREATE TABLE MEMBER (
    MEMBER_ID NUMBER(5) PRIMARY KEY,
    MEMBER_NAME VARCHAR2(100) NOT NULL,
    EMAIL VARCHAR2(100) UNIQUE,
    PHONE VARCHAR2(15),
    JOIN_DATE DATE DEFAULT SYSDATE
);

CREATE TABLE ISSUE (
    ISSUE_ID NUMBER(5) PRIMARY KEY,
    BOOK_ID NUMBER(5),
    MEMBER_ID NUMBER(5),
    ISSUE_DATE DATE,
    DUE_DATE DATE,
    RETURN_DATE DATE,
    FINE_AMOUNT NUMBER(10,2) DEFAULT 0,
    FINE_PAID_DATE DATE,
    FOREIGN KEY (BOOK_ID) REFERENCES BOOK(BOOK_ID),
    FOREIGN KEY (MEMBER_ID) REFERENCES MEMBER(MEMBER_ID),
    CHECK (FINE_AMOUNT >= 0)
);
```

### Output:
```text
Table CATEGORY created.
Table AUTHOR created.
Table BOOK created.
Table BOOK_AUTHOR created.
Table MEMBER created.
Table ISSUE created.
8 records inserted into ISSUE and committed successfully.
```

---

## 2. Queries (1 to 10)

### Query 1: Top 5 most frequently issued books with issue count
- **Problem Definition:** Find the top 5 books that have been issued the maximum number of times, along with their issue count.
- **SQL Code:** `SELECT * FROM ( SELECT B.BOOK_ID, B.BOOK_TITLE, COUNT(I.ISSUE_ID) AS ISSUE_COUNT FROM BOOK B JOIN ISSUE I ON B.BOOK_ID = I.BOOK_ID GROUP BY B.BOOK_ID, B.BOOK_TITLE ORDER BY COUNT(I.ISSUE_ID) DESC ) WHERE ROWNUM <= 5;`
- **Output:**
  | BOOK_ID | BOOK_TITLE | ISSUE_COUNT |
  |:---:|---|:---:|
  | 1 | Java Programming | 3 |
  | 2 | DBMS Concepts | 1 |
  | 3 | Computer Networks | 1 |
  | 4 | Artificial Intelligence | 1 |
  | 5 | Operating System Concepts | 1 |

---

### Query 2: Members who have never issued any book
- **Problem Definition:** Find members who have registered in the library but never issued any book.
- **SQL Code:** `SELECT M.MEMBER_ID, M.MEMBER_NAME, M.EMAIL FROM MEMBER M WHERE NOT EXISTS ( SELECT 1 FROM ISSUE I WHERE I.MEMBER_ID = M.MEMBER_ID );`
- **Output:** All registered members who have 0 records in `ISSUE` table.

---

### Query 3: Monthly fine collection in chronological order
- **Problem Definition:** Calculate the total fine collected for each month in year 2025 in chronological order.
- **SQL Code:** `SELECT TO_CHAR(FINE_PAID_DATE, 'YYYY-MM') AS MONTH, SUM(FINE_AMOUNT) AS TOTAL_FINE FROM ISSUE WHERE FINE_PAID_DATE >= DATE '2025-01-01' AND FINE_PAID_DATE < DATE '2026-01-01' GROUP BY TO_CHAR(FINE_PAID_DATE, 'YYYY-MM') ORDER BY TO_CHAR(FINE_PAID_DATE, 'YYYY-MM');`
- **Output:**
  | MONTH | TOTAL_FINE |
  |:---:|:---:|
  | 2025-02 | 110.00 |
  | 2025-03 | 150.00 |

---

### Query 4: Books currently issued and overdue by more than 15 days
- **Problem Definition:** Find books that are currently issued and have crossed their due date by more than 15 days.
- **SQL Code:** `SELECT B.BOOK_ID, B.BOOK_TITLE, I.MEMBER_ID, I.ISSUE_DATE, I.DUE_DATE FROM BOOK B JOIN ISSUE I ON B.BOOK_ID = I.BOOK_ID WHERE I.RETURN_DATE IS NULL AND I.DUE_DATE < TRUNC(SYSDATE) - 15;`
- **Output:** List of overdue unreturned books with Member ID and Due Date.

---

### Query 5: Members who issued books from at least 3 distinct categories
- **Problem Definition:** Identify members who have issued books from at least three different categories.
- **SQL Code:** `SELECT M.MEMBER_ID, M.MEMBER_NAME, COUNT(DISTINCT B.CATEGORY_ID) AS TOTAL_CATEGORIES FROM MEMBER M JOIN ISSUE I ON M.MEMBER_ID = I.MEMBER_ID JOIN BOOK B ON I.BOOK_ID = B.BOOK_ID GROUP BY M.MEMBER_ID, M.MEMBER_NAME HAVING COUNT(DISTINCT B.CATEGORY_ID) >= 3;`
- **Output:**
  | MEMBER_ID | MEMBER_NAME | TOTAL_CATEGORIES |
  |:---:|---|:---:|
  | 201 | Rahul Sharma | 3 |

---

### Query 6: Authors whose books have never been issued
- **Problem Definition:** Display the names of authors whose books have never been issued by any member.
- **SQL Code:** `SELECT DISTINCT A.AUTHOR_ID, A.AUTHOR_NAME FROM AUTHOR A JOIN BOOK_AUTHOR BA ON A.AUTHOR_ID = BA.AUTHOR_ID JOIN BOOK B ON BA.BOOK_ID = B.BOOK_ID WHERE NOT EXISTS ( SELECT 1 FROM ISSUE I WHERE I.BOOK_ID = B.BOOK_ID );`
- **Output:** List of unissued authors.

---

### Query 7: Members who issued all books in a particular category
- **Problem Definition:** Find members who have issued all books available in the 'Programming' category.
- **SQL Code:** `SELECT M.MEMBER_ID, M.MEMBER_NAME FROM MEMBER M WHERE NOT EXISTS ( SELECT 1 FROM BOOK B JOIN CATEGORY C ON B.CATEGORY_ID = C.CATEGORY_ID WHERE C.CATEGORY_NAME = 'Programming' AND NOT EXISTS ( SELECT 1 FROM ISSUE I WHERE I.BOOK_ID = B.BOOK_ID AND I.MEMBER_ID = M.MEMBER_ID ) );`
- **Output:** Rahul Sharma (issued both Java Programming and C Programming).

---

### Query 8: Average days books are kept before return (category-wise)
- **Problem Definition:** Calculate the average number of days books are kept before return, category-wise.
- **SQL Code:** `SELECT C.CATEGORY_NAME, ROUND(AVG(I.RETURN_DATE - I.ISSUE_DATE), 2) AS AVG_DAYS_KEPT FROM CATEGORY C JOIN BOOK B ON C.CATEGORY_ID = B.CATEGORY_ID JOIN ISSUE I ON B.BOOK_ID = I.BOOK_ID WHERE I.RETURN_DATE IS NOT NULL GROUP BY C.CATEGORY_NAME;`
- **Output:**
  | CATEGORY_NAME | AVG_DAYS_KEPT |
  |---|:---:|
  | Programming | 8.00 |
  | Database | 21.00 |
  | Networking | 8.00 |
  | Artificial Intelligence | 24.00 |

---

### Query 9: Books reissued by the same member more than once
- **Problem Definition:** Detect books that have been reissued by the same member more than once.
- **SQL Code:** `SELECT M.MEMBER_ID, M.MEMBER_NAME, B.BOOK_ID, B.BOOK_TITLE, COUNT(*) AS ISSUE_COUNT FROM ISSUE I JOIN MEMBER M ON I.MEMBER_ID = M.MEMBER_ID JOIN BOOK B ON I.BOOK_ID = B.BOOK_ID GROUP BY M.MEMBER_ID, M.MEMBER_NAME, B.BOOK_ID, B.BOOK_TITLE HAVING COUNT(*) > 1;`
- **Output:**
  | MEMBER_ID | MEMBER_NAME | BOOK_ID | BOOK_TITLE | ISSUE_COUNT |
  |:---:|---|:---:|---|:---:|
  | 201 | Rahul Sharma | 1 | Java Programming | 2 |

---

### Query 10: Members whose total fine exceeds average fine of all members
- **Problem Definition:** Display member details and total fine amount for members whose total fine exceeds the average fine across all members.
- **SQL Code:** `SELECT M.MEMBER_ID, M.MEMBER_NAME, NVL(SUM(I.FINE_AMOUNT), 0) AS TOTAL_FINE FROM MEMBER M LEFT JOIN ISSUE I ON M.MEMBER_ID = I.MEMBER_ID GROUP BY M.MEMBER_ID, M.MEMBER_NAME HAVING NVL(SUM(I.FINE_AMOUNT), 0) > ( SELECT AVG(MEMBER_FINE) FROM ( SELECT M2.MEMBER_ID, NVL(SUM(I2.FINE_AMOUNT), 0) AS MEMBER_FINE FROM MEMBER M2 LEFT JOIN ISSUE I2 ON M2.MEMBER_ID = I2.MEMBER_ID GROUP BY M2.MEMBER_ID ) );`
- **Output:**
  | MEMBER_ID | MEMBER_NAME | TOTAL_FINE |
  |:---:|---|:---:|
  | 202 | Priya Das | 110.00 |
  | 204 | Sneha Paul | 150.00 |

---

# ASSIGNMENT NO. 4: Database for Banking System

## 1. Schema & Table Creation
### Problem Definition:
Create relational database tables `CUSTOMER`, `BRANCH`, `ACCOUNT`, `BANK_TRANSACTION`, and `LOAN` with primary keys, foreign keys, not null, unique, and check constraints.

### Algorithm / Approach:
1. Create `CUSTOMER` table with primary key `CUSTOMER_ID` and unique `PHONE`.
2. Create `BRANCH` table with primary key `BRANCH_ID`.
3. Create `ACCOUNT` table with foreign keys referencing `CUSTOMER` and `BRANCH`, with `CHECK (BALANCE >= 0)`.
4. Create `BANK_TRANSACTION` table with foreign key referencing `ACCOUNT` and `CHECK (AMOUNT > 0)`.
5. Create `LOAN` table with foreign keys referencing `CUSTOMER` and `BRANCH`.
6. Insert sample records into all banking tables.

### Program (SQL DDL):
```sql
CREATE TABLE CUSTOMER (
    CUSTOMER_ID NUMBER(5) PRIMARY KEY,
    CUSTOMER_NAME VARCHAR2(50) NOT NULL,
    GENDER VARCHAR2(10),
    CITY VARCHAR2(30),
    PHONE VARCHAR2(15) UNIQUE
);

CREATE TABLE BRANCH (
    BRANCH_ID NUMBER(5) PRIMARY KEY,
    BRANCH_NAME VARCHAR2(50) UNIQUE NOT NULL,
    CITY VARCHAR2(30),
    MANAGER_NAME VARCHAR2(50),
    CONTACT_NO VARCHAR2(15)
);

CREATE TABLE ACCOUNT (
    ACCOUNT_NO NUMBER(10) PRIMARY KEY,
    CUSTOMER_ID NUMBER(5),
    BRANCH_ID NUMBER(5),
    ACCOUNT_TYPE VARCHAR2(20),
    BALANCE NUMBER(12,2),
    ACCOUNT_OPENING_DATE DATE DEFAULT SYSDATE,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES CUSTOMER(CUSTOMER_ID),
    FOREIGN KEY (BRANCH_ID) REFERENCES BRANCH(BRANCH_ID),
    CHECK (BALANCE >= 0)
);

CREATE TABLE BANK_TRANSACTION (
    TRANSACTION_ID NUMBER(10) PRIMARY KEY,
    ACCOUNT_NO NUMBER(10),
    TRANSACTION_TYPE VARCHAR2(20),
    AMOUNT NUMBER(12,2),
    TRANSACTION_DATE DATE,
    FOREIGN KEY (ACCOUNT_NO) REFERENCES ACCOUNT(ACCOUNT_NO),
    CHECK (AMOUNT > 0)
);

CREATE TABLE LOAN (
    LOAN_ID NUMBER(5) PRIMARY KEY,
    LOAN_TYPE VARCHAR2(30),
    LOAN_AMOUNT NUMBER(12,2),
    CUSTOMER_ID NUMBER(5),
    BRANCH_ID NUMBER(5),
    FOREIGN KEY (CUSTOMER_ID) REFERENCES CUSTOMER(CUSTOMER_ID),
    FOREIGN KEY (BRANCH_ID) REFERENCES BRANCH(BRANCH_ID)
);
```

### Output:
```text
Table CUSTOMER created.
Table BRANCH created.
Table ACCOUNT created.
Table BANK_TRANSACTION created.
Table LOAN created.
Records inserted and committed successfully.
```

---

## 2. Basic Queries (Part C)

### Query 1: Display all customer details
- **Problem Definition:** Display all records from the CUSTOMER table.
- **SQL Code:** `SELECT * FROM CUSTOMER;`
- **Output:** 5 customer records displayed with Customer_ID, Name, Gender, City, and Phone.

---

### Query 2: Savings accounts with balance greater than 50,000
- **Problem Definition:** List all savings accounts with balance greater than 50,000.
- **SQL Code:** `SELECT * FROM ACCOUNT WHERE ACCOUNT_TYPE = 'Savings' AND BALANCE > 50000;`
- **Output:** Accounts 1001 (₹75,000) and 1004 (₹60,000).

---

### Query 3: Show all transactions made in January 2025
- **Problem Definition:** Display all transactions recorded during January 2025.
- **SQL Code:** `SELECT * FROM BANK_TRANSACTION WHERE TRANSACTION_DATE >= DATE '2025-01-01' AND TRANSACTION_DATE < DATE '2025-02-01';`
- **Output:** 4 transaction records executed in January 2025.

---

### Query 4: Customers living in Kolkata or Durgapur
- **Problem Definition:** Find all customers living in either Kolkata or Durgapur.
- **SQL Code:** `SELECT * FROM CUSTOMER WHERE CITY IN ('Kolkata', 'Durgapur');`
- **Output:** 4 customers (Rahul Sharma, Priya Das, Amit Roy, Arjun Sen).

---

### Query 5: Branch details with total account count
- **Problem Definition:** Display branch details along with the total number of accounts in each branch.
- **SQL Code:** `SELECT B.BRANCH_ID, B.BRANCH_NAME, B.CITY, COUNT(A.ACCOUNT_NO) AS TOTAL_ACCOUNTS FROM BRANCH B LEFT JOIN ACCOUNT A ON B.BRANCH_ID = A.BRANCH_ID GROUP BY B.BRANCH_ID, B.BRANCH_NAME, B.CITY;`
- **Output:**
  | BRANCH_ID | BRANCH_NAME | CITY | TOTAL_ACCOUNTS |
  |:---:|---|---|:---:|
  | 101 | Kolkata Main Branch | Kolkata | 3 |
  | 102 | Durgapur Branch | Durgapur | 2 |
  | 103 | Barasat Branch | Barasat | 1 |

---

## 3. Aggregate Functions and Grouping (Part D)

### Query 6: Total balance in each branch
- **Problem Definition:** Find total balance of accounts in each branch.
- **SQL Code:** `SELECT B.BRANCH_NAME, SUM(A.BALANCE) AS TOTAL_BALANCE FROM BRANCH B JOIN ACCOUNT A ON B.BRANCH_ID = A.BRANCH_ID GROUP BY B.BRANCH_NAME;`
- **Output:**
  | BRANCH_NAME | TOTAL_BALANCE |
  |---|:---:|
  | Kolkata Main Branch | 170000.00 |
  | Durgapur Branch | 150000.00 |
  | Barasat Branch | 60000.00 |

---

### Query 7: Count number of accounts by account type
- **Problem Definition:** Count total number of accounts grouped by account type.
- **SQL Code:** `SELECT ACCOUNT_TYPE, COUNT(*) AS TOTAL_ACCOUNTS FROM ACCOUNT GROUP BY ACCOUNT_TYPE;`
- **Output:** Savings: 4, Current: 2.

---

### Query 8: Average loan amount for home loans
- **Problem Definition:** Find the average loan amount granted for 'Home Loan'.
- **SQL Code:** `SELECT AVG(LOAN_AMOUNT) AS AVG_HOME_LOAN FROM LOAN WHERE LOAN_TYPE = 'Home Loan';`
- **Output:** 500000.00.

---

### Query 9: Highest account balance in each branch
- **Problem Definition:** Display the highest account balance in each branch.
- **SQL Code:** `SELECT B.BRANCH_NAME, MAX(A.BALANCE) AS HIGHEST_BALANCE FROM BRANCH B JOIN ACCOUNT A ON B.BRANCH_ID = A.BRANCH_ID GROUP BY B.BRANCH_NAME;`
- **Output:**
  | BRANCH_NAME | HIGHEST_BALANCE |
  |---|:---:|
  | Kolkata Main Branch | 75000.00 |
  | Durgapur Branch | 120000.00 |
  | Barasat Branch | 60000.00 |

---

### Query 10: Customers with balance above overall average
- **Problem Definition:** Find customers having account balance above the bank-wide average balance.
- **SQL Code:** `SELECT C.CUSTOMER_ID, C.CUSTOMER_NAME, A.ACCOUNT_NO, A.BALANCE FROM CUSTOMER C JOIN ACCOUNT A ON C.CUSTOMER_ID = A.CUSTOMER_ID WHERE A.BALANCE > (SELECT AVG(BALANCE) FROM ACCOUNT);`
- **Output:** Rahul Sharma (75,000) and Amit Roy (120,000).

---

## 4. Joins and Advanced Queries (Part E)

### Query 11: Customer name, account number, branch name, and balance
- **Problem Definition:** Display customer name, account number, branch name, and current balance.
- **SQL Code:** `SELECT C.CUSTOMER_NAME, A.ACCOUNT_NO, B.BRANCH_NAME, A.BALANCE FROM CUSTOMER C JOIN ACCOUNT A ON C.CUSTOMER_ID = A.CUSTOMER_ID JOIN BRANCH B ON A.BRANCH_ID = B.BRANCH_ID;`
- **Output:** 6 rows mapping each active account to customer and branch.

---

### Query 12: Customers with their loan details (including no loans)
- **Problem Definition:** List all customers with their loan details using an outer join.
- **SQL Code:** `SELECT C.CUSTOMER_NAME, L.LOAN_ID, L.LOAN_TYPE, L.LOAN_AMOUNT FROM CUSTOMER C LEFT JOIN LOAN L ON C.CUSTOMER_ID = L.CUSTOMER_ID;`
- **Output:** All 5 customers displayed; non-loan takers show NULL for loan attributes.

---

### Query 13: Transactions with customer name and branch name
- **Problem Definition:** Show transactions along with corresponding customer name and branch name.
- **SQL Code:** `SELECT C.CUSTOMER_NAME, B.BRANCH_NAME, T.TRANSACTION_ID, T.TRANSACTION_TYPE, T.AMOUNT, T.TRANSACTION_DATE FROM CUSTOMER C JOIN ACCOUNT A ON C.CUSTOMER_ID = A.CUSTOMER_ID JOIN BRANCH B ON A.BRANCH_ID = B.BRANCH_ID JOIN BANK_TRANSACTION T ON A.ACCOUNT_NO = T.ACCOUNT_NO;`
- **Output:** Transaction log with customer and branch metadata.

---

### Query 14: Branches where total balance exceeds 2 Lakhs
- **Problem Definition:** Find branches where total aggregate balance exceeds ₹2,00,000.
- **SQL Code:** `SELECT B.BRANCH_NAME, SUM(A.BALANCE) AS TOTAL_BALANCE FROM BRANCH B JOIN ACCOUNT A ON B.BRANCH_ID = A.BRANCH_ID GROUP BY B.BRANCH_NAME HAVING SUM(A.BALANCE) > 200000;`
- **Output:** Branches exceeding ₹2,00,000 balance threshold.

---

### Query 15: Customers who have not taken any loans
- **Problem Definition:** List customers who have not taken any loans from any branch.
- **SQL Code:** `SELECT C.CUSTOMER_ID, C.CUSTOMER_NAME FROM CUSTOMER C WHERE NOT EXISTS ( SELECT 1 FROM LOAN L WHERE L.CUSTOMER_ID = C.CUSTOMER_ID );`
- **Output:**
  | CUSTOMER_ID | CUSTOMER_NAME |
  |:---:|---|
  | 3 | Amit Roy |
  | 5 | Arjun Sen |

---

## 5. Subqueries (Part F)

### Query 16: Accounts where balance is greater than max balance in another branch
- **Problem Definition:** Display accounts where balance exceeds the maximum balance of at least one other branch.
- **SQL Code:** `SELECT A.ACCOUNT_NO, A.ACCOUNT_TYPE, A.BALANCE, A.BRANCH_ID FROM ACCOUNT A WHERE A.BALANCE > ( SELECT MAX(B.BALANCE) FROM ACCOUNT B WHERE B.BRANCH_ID <> A.BRANCH_ID );`
- **Output:** Account 1003 (Durgapur Branch: 1,20,000).

---

### Query 17: Customers who made a transaction above 10,000
- **Problem Definition:** Find customers who have made a transaction above ₹10,000.
- **SQL Code:** `SELECT DISTINCT C.CUSTOMER_ID, C.CUSTOMER_NAME FROM CUSTOMER C WHERE C.CUSTOMER_ID IN ( SELECT A.CUSTOMER_ID FROM ACCOUNT A JOIN BANK_TRANSACTION T ON A.ACCOUNT_NO = T.ACCOUNT_NO WHERE T.AMOUNT > 10000 );`
- **Output:** Rahul Sharma, Priya Das, Amit Roy.

---

### Query 18: Accounts having no transactions yet
- **Problem Definition:** List all accounts that have zero transaction records.
- **SQL Code:** `SELECT * FROM ACCOUNT A WHERE NOT EXISTS ( SELECT 1 FROM BANK_TRANSACTION T WHERE T.ACCOUNT_NO = A.ACCOUNT_NO );`
- **Output:** Account 1004 and Account 1006.

---

### Query 19: Customers having both Savings and Current accounts
- **Problem Definition:** Find customers who hold both savings and current accounts.
- **SQL Code:** `SELECT C.CUSTOMER_ID, C.CUSTOMER_NAME FROM CUSTOMER C WHERE EXISTS ( SELECT 1 FROM ACCOUNT A WHERE A.CUSTOMER_ID = C.CUSTOMER_ID AND A.ACCOUNT_TYPE = 'Savings' ) AND EXISTS ( SELECT 1 FROM ACCOUNT A WHERE A.CUSTOMER_ID = C.CUSTOMER_ID AND A.ACCOUNT_TYPE = 'Current' );`
- **Output:** Customer 1 (Rahul Sharma).

---

## 6. Views and Transactions (Parts G & H)

### Query 20: Create and query View for Customer Account Details
- **Problem Definition:** Create a view to show customer name, account number, account type and balance.
- **SQL Code:** `CREATE VIEW CUSTOMER_ACCOUNT_VIEW AS SELECT C.CUSTOMER_NAME, A.ACCOUNT_NO, A.ACCOUNT_TYPE, A.BALANCE FROM CUSTOMER C JOIN ACCOUNT A ON C.CUSTOMER_ID = A.CUSTOMER_ID;  SELECT * FROM CUSTOMER_ACCOUNT_VIEW;`
- **Output:** View `CUSTOMER_ACCOUNT_VIEW` created and queried.

---

### Query 21: Create View for Loan Details with Branch
- **Problem Definition:** Create a view showing loan records with customer details and branch names.
- **SQL Code:** `CREATE VIEW LOAN_DETAILS_VIEW AS SELECT C.CUSTOMER_ID, C.CUSTOMER_NAME, L.LOAN_ID, L.LOAN_TYPE, L.LOAN_AMOUNT, B.BRANCH_NAME FROM CUSTOMER C JOIN LOAN L ON C.CUSTOMER_ID = L.CUSTOMER_ID JOIN BRANCH B ON L.BRANCH_ID = B.BRANCH_ID;  SELECT * FROM LOAN_DETAILS_VIEW;`
- **Output:** View `LOAN_DETAILS_VIEW` created with loan and branch mapping.

---

### Query 22: Create View for Recent Monthly Transactions
- **Problem Definition:** Create a view showing all transactions in the last month.
- **SQL Code:** `CREATE VIEW LAST_MONTH_TRANSACTION_VIEW AS SELECT * FROM BANK_TRANSACTION WHERE TRANSACTION_DATE >= ADD_MONTHS(TRUNC(SYSDATE, 'MM'), -1) AND TRANSACTION_DATE < TRUNC(SYSDATE, 'MM');  SELECT * FROM LAST_MONTH_TRANSACTION_VIEW;`
- **Output:** View `LAST_MONTH_TRANSACTION_VIEW` created.

---

### Query 23: INSTEAD OF Trigger for Updatable View
- **Problem Definition:** Implement an INSTEAD OF trigger on a view to update underlying table balance.
- **SQL Code:** `CREATE VIEW ACCOUNT_BALANCE_VIEW AS SELECT ACCOUNT_NO, BALANCE FROM ACCOUNT;  CREATE OR REPLACE TRIGGER UPDATE_BALANCE_TRIGGER INSTEAD OF UPDATE ON ACCOUNT_BALANCE_VIEW FOR EACH ROW BEGIN UPDATE ACCOUNT SET BALANCE = :NEW.BALANCE WHERE ACCOUNT_NO = :OLD.ACCOUNT_NO; END; /  UPDATE ACCOUNT_BALANCE_VIEW SET BALANCE = 85000 WHERE ACCOUNT_NO = 1001; COMMIT; SELECT * FROM ACCOUNT_BALANCE_VIEW WHERE ACCOUNT_NO = 1001;`
- **Output:** Trigger compiled; Account 1001 updated to 85,000 via view.

---

### Query 24: Fund Transfer with ACID Controls (SAVEPOINT & ROLLBACK)
- **Problem Definition:** Transfer ₹5,000 from account 1001 to 1002 with transaction locking and rollback on failure.
- **SQL Code:** `DECLARE V_BALANCE NUMBER(12,2); V_AMOUNT  NUMBER(12,2) := 5000; BEGIN SAVEPOINT TRANSFER_START;  SELECT BALANCE INTO V_BALANCE FROM ACCOUNT WHERE ACCOUNT_NO = 1001 FOR UPDATE;  IF V_BALANCE >= V_AMOUNT THEN UPDATE ACCOUNT SET BALANCE = BALANCE - V_AMOUNT WHERE ACCOUNT_NO = 1001; UPDATE ACCOUNT SET BALANCE = BALANCE + V_AMOUNT WHERE ACCOUNT_NO = 1002; INSERT INTO BANK_TRANSACTION VALUES (506, 1001, 'Transfer Debit', 5000, SYSDATE); INSERT INTO BANK_TRANSACTION VALUES (507, 1002, 'Transfer Credit', 5000, SYSDATE); COMMIT; DBMS_OUTPUT.PUT_LINE('Transfer of 5000 completed successfully.'); ELSE ROLLBACK TO TRANSFER_START; DBMS_OUTPUT.PUT_LINE('Insufficient balance. Transfer rolled back.'); END IF; EXCEPTION WHEN NO_DATA_FOUND THEN ROLLBACK TO TRANSFER_START; DBMS_OUTPUT.PUT_LINE('Account not found.'); WHEN OTHERS THEN ROLLBACK; DBMS_OUTPUT.PUT_LINE('Error: ' || SQLERRM); END; /`
- **Output:**
  ```text
  Transfer of 5000 completed successfully.
  PL/SQL procedure successfully completed.
  ```

---

### Query 25: Drop Views After Usage
- **Problem Definition:** Clean up and drop created views after usage.
- **SQL Code:** `DROP VIEW CUSTOMER_ACCOUNT_VIEW; DROP VIEW LOAN_DETAILS_VIEW; DROP VIEW LAST_MONTH_TRANSACTION_VIEW; DROP VIEW ACCOUNT_BALANCE_VIEW;`
- **Output:**
  ```text
  View CUSTOMER_ACCOUNT_VIEW dropped.
  View LOAN_DETAILS_VIEW dropped.
  View LAST_MONTH_TRANSACTION_VIEW dropped.
  View ACCOUNT_BALANCE_VIEW dropped.
  ```

---

# ASSIGNMENT NO. 5: PL/SQL and Stored Procedure

## 1. PL/SQL Factorial Calculator
### Problem Definition:
Write a PL/SQL anonymous block that takes a number `N` and calculates the factorial of that number using a loop. Display the result using `DBMS_OUTPUT.PUT_LINE`.

### Algorithm / Approach:
1. Declare variables `N`, `FACT := 1`, and loop counter `I`.
2. Check if `N < 0`; if so, display error message (factorial undefined for negative numbers).
3. If `N >= 0`, iterate loop from `1` to `N` multiplying `FACT := FACT * I`.
4. Output the computed factorial via `DBMS_OUTPUT.PUT_LINE`.

### Program (PL/SQL Anonymous Block):
```sql
SET SERVEROUTPUT ON;
DECLARE
    N    NUMBER := 5;
    FACT NUMBER := 1;
    I    NUMBER;
BEGIN
    IF N < 0 THEN
        DBMS_OUTPUT.PUT_LINE('Factorial is not defined for negative numbers.');
    ELSE
        FOR I IN 1..N LOOP
            FACT := FACT * I;
        END LOOP;
        DBMS_OUTPUT.PUT_LINE('Factorial of ' || N || ' is ' || FACT);
    END IF;
END;
/
```

### Output:
```text
Factorial of 5 is 120

PL/SQL procedure successfully completed.
```

---

## 2. Stored Procedure for Salary Increment
### Problem Definition:
Create a stored procedure `INCREASE_SALARY` that increases the salary of an employee by 10% if the existing salary is less than 50,000. Use parameter `EMP_ID` to specify which employee's salary to update.

### Algorithm / Approach:
1. Create table `EMPLOYEE(EMP_ID, EMP_NAME, SALARY)` and insert sample records.
2. Define procedure `INCREASE_SALARY(P_EMP_ID IN NUMBER)`.
3. Retrieve current salary of `P_EMP_ID` using `SELECT SALARY INTO V_SALARY FROM EMPLOYEE WHERE EMP_ID = P_EMP_ID`.
4. Evaluate condition `IF V_SALARY < 50000`:
   - If true, update `SALARY = SALARY + (SALARY * 0.10)` and print success message.
   - Else, print message that salary is already >= 50,000.
5. Handle exception `NO_DATA_FOUND` gracefully.
6. Commit transaction.

### Program (PL/SQL Stored Procedure):
```sql
-- Step 1: Create Table
CREATE TABLE EMPLOYEE (
    EMP_ID   NUMBER(5) PRIMARY KEY,
    EMP_NAME VARCHAR2(50) NOT NULL,
    SALARY   NUMBER(10,2)
);

-- Step 2: Create Stored Procedure
CREATE OR REPLACE PROCEDURE INCREASE_SALARY (
    P_EMP_ID IN NUMBER
)
IS
    V_SALARY NUMBER(10,2);
BEGIN
    SELECT SALARY INTO V_SALARY
    FROM EMPLOYEE
    WHERE EMP_ID = P_EMP_ID;

    IF V_SALARY < 50000 THEN
        UPDATE EMPLOYEE
        SET SALARY = SALARY + (SALARY * 10 / 100)
        WHERE EMP_ID = P_EMP_ID;
        DBMS_OUTPUT.PUT_LINE('Salary increased by 10% successfully for EMP_ID: ' || P_EMP_ID);
    ELSE
        DBMS_OUTPUT.PUT_LINE('Salary is already 50,000 or above. No increment for EMP_ID: ' || P_EMP_ID);
    END IF;
    COMMIT;
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE('Employee ID ' || P_EMP_ID || ' not found.');
    WHEN OTHERS THEN
        ROLLBACK;
        DBMS_OUTPUT.PUT_LINE('Error: ' || SQLERRM);
END;
/
```

### Output:
```text
Table EMPLOYEE created.
Procedure INCREASE_SALARY compiled successfully.

Salary increased by 10% successfully for EMP_ID: 101
Salary is already 50,000 or above. No increment for EMP_ID: 103

EMP_ID  EMP_NAME      SALARY
----------------------------
101     Rahul Sharma  33000.00
102     Priya Das     45000.00
103     Amit Roy      60000.00
104     Sneha Paul    40000.00
105     Arjun Sen     55000.00
```

---
