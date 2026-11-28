# Assignment 4: Banking System

## Official Question & Schema (from DBMS_Lab_Assignments_3_4_5_MCA.pdf)

ASSIGNMENT NO. 4
Database for Banking System
Reference: Lab Manual, Pages 7–9
Aim: To understand SQL capabilities for managing, analyzing and transforming data within relational databases using table creation, constraints, aggregate functions, joins, subqueries, views and transactions.

### Schema:
1. `CUSTOMER (CUSTOMER_ID INTEGER PRIMARY KEY, CUSTOMER_NAME TEXT NOT NULL, GENDER TEXT, CITY TEXT, PHONE TEXT UNIQUE)`
2. `BRANCH (BRANCH_ID INTEGER PRIMARY KEY, BRANCH_NAME TEXT UNIQUE NOT NULL, CITY TEXT, MANAGER_NAME TEXT, CONTACT_NO TEXT)`
3. `ACCOUNT (ACCOUNT_NO INTEGER PRIMARY KEY, CUSTOMER_ID INTEGER, BRANCH_ID INTEGER, ACCOUNT_TYPE TEXT, BALANCE REAL CHECK(BALANCE >= 0), ACCOUNT_OPENING_DATE TEXT, FOREIGN KEY (CUSTOMER_ID) REFERENCES CUSTOMER(CUSTOMER_ID), FOREIGN KEY (BRANCH_ID) REFERENCES BRANCH(BRANCH_ID))`
4. `BANK_TRANSACTION (TRANSACTION_ID INTEGER PRIMARY KEY, ACCOUNT_NO INTEGER, TRANSACTION_TYPE TEXT, AMOUNT REAL CHECK(AMOUNT > 0), TRANSACTION_DATE TEXT, FOREIGN KEY (ACCOUNT_NO) REFERENCES ACCOUNT(ACCOUNT_NO))`
5. `LOAN (LOAN_ID INTEGER PRIMARY KEY, LOAN_TYPE TEXT, LOAN_AMOUNT REAL, CUSTOMER_ID INTEGER, BRANCH_ID INTEGER, FOREIGN KEY (CUSTOMER_ID) REFERENCES CUSTOMER(CUSTOMER_ID), FOREIGN KEY (BRANCH_ID) REFERENCES BRANCH(BRANCH_ID))`

### Queries & Operations:
- **Part C (Basic Queries):**
  1. Display all customer details.
  2. List all savings accounts with balance greater than 50,000.
  3. Show all transactions made in January 2025.
  4. Find all customers living in Kolkata or Durgapur.
  5. Display branch details along with total number of accounts in each branch.
- **Part D (Aggregate Functions & Grouping):**
  6. Find total balance in each branch.
  7. Count number of accounts by account type.
  8. Find the average loan amount for home loans.
  9. Display the highest account balance in each branch.
  10. Find customers having balance above average balance.
- **Part E (Joins & Advanced Queries):**
  11. Display customer name, account number, branch name and balance.
  12. List customers with their loan details, if any.
  13. Show transactions along with customer name and branch name.
  14. Find branches where total balance exceeds 2 lakh.
  15. List customers who have not taken any loans.
- **Part F (Subqueries):**
  16. Display accounts where balance is greater than maximum balance in another branch.
  17. Find customers who made a transaction above 10,000.
  18. List accounts having no transactions yet.
  19. Find customers having both savings and current accounts.
- **Part G & H (Views & Transactions):**
  20. Create and query view for customer account details.
  21. Create view showing loans with customer details and branch.
  22. Create view showing all transactions in the last month.
  23. Update balance through view with trigger logic.
  24. Fund transfer with transaction control (ACID atomicity & rollback).
  25. Drop views after usage.
