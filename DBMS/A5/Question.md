# Assignment 5: PL/SQL and Stored Procedure

## Official Question & Schema (from DBMS_Lab_Assignments_3_4_5_MCA.pdf)

ASSIGNMENT NO. 5
PL/SQL and Stored Procedure
Reference: Lab Manual, Page 9
Aim: To understand PL/SQL programming, anonymous blocks, loops, conditional statements and stored procedures in Oracle Database.

### Question 1: PL/SQL Factorial Calculator
Write a PL/SQL anonymous block that takes a number N and calculates the factorial of that number using a loop. Display the result using DBMS_OUTPUT.PUT_LINE.

### Question 2: Stored Procedure for Salary Increment
Create a stored procedure to update salary that increases the salary of an employee by 10% if the salary is less than 50,000. Use a parameter EMP_ID to specify which employee's salary to update.
- Step 1: Create EMPLOYEE table `(EMP_ID NUMBER(5) PRIMARY KEY, EMP_NAME VARCHAR2(50) NOT NULL, SALARY NUMBER(10,2))`
- Step 2: Insert sample records
- Step 3: Create procedure `INCREASE_SALARY(P_EMP_ID IN NUMBER)`
- Step 4: Execute procedure for employee with salary < 50,000 and >= 50,000
- Step 5: Display updated employee records
