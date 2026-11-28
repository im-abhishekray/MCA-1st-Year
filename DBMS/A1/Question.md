# Assignment 1: Student Database

## Official Question & Schema (from DBMS.pdf)

ASSIGNMENT NO. 1 
Database for Student 
………………………………………………………………………… 
Aim: The aim of fundamental database concepts is to establish a solid foundation 
for designing, managing, and optimizing databases to effectively store, retrieve, 
and secure data. This involves understanding and applying principles related to 
database structure, data manipulation, integrity, performance, security, and 
recovery. 
 Problem Statement: 
Consider the following schema of a relational database: 
 
STUD_MEMBER (Roll_no varchar2(16), Name varchar2(20), Dept_id number (2), Semester number (1), 
Contact_no number (10), Gender varchar2(1)); 
DEPARTMENT (Dept_id number (2), Dept_name varchar2(20),Dept_loc varchar2(20)); 
 
1. Create the tables with appropriate SQL commands without enforcing any integrity constraints. 
Display the table. Insert sufficient data. Where Name and Gender must not be NULL. Write proper 
SQL commands and show the output for each of the following queries. 
Roll_no Name Dept_id Semester Contact_no Gender 
BWU/BIT/19/01 Ankur Das 1 1 271210011 M 
BWU/BIT/19/02 Kamal Saha 1 1 2321222211 M 
BWU/BIT/19/03 Ankita Banerjee 1 1 1121213311 F 
BWU/BEE/19/01 Kamal Nandy 2 3 1231233344 F 
BWU/BCE/19/08 Amit Saha 3 3 4536677667 M 
BWU/BEE/19/014 Avijit Ghosh 2 1 3232327643 M 
BWU/BEE/19/09 Ganesh Sill 2 3 1242447644 M 
BWU/BCE/19/05 Sheta Thakur 3 1 6463426789 F 
BWU/BCE/19/012 Puja Patra 3 3 3286562345 F 
BWU/BEE/19/015 Kamal Halder 2 3 2574225678 F 
BWU/BME/19/06 Kiran das 5 1 7541242345 F 
 
 
 
 
 
 
            3               Name of the Faculty: MR. PRANABESH SENGUPTA 
                              Designation and Department: ASSISTANT PROFESSOR & CSS  
                              Brainware University, Kolkata 
  
 
Dept_id Dept_Name Dept_loc 
1 Information technology Kolkata 
2 Electrical Barasat 
3 Civil Barasat 
4 Mechanical Kolkata 
5 Electronics Barasat 
1. Write a SQL query to display all records from the STUDENT table. 
2. Display Roll_no, Name, and Gender of all students. 
3. List all students who belong to Department ID = 2. 
4. Display details of students studying in Semester 1. 
5. Show names of all female students. 
6. Display students whose Gender is Male. 
7. Find students whose Department ID is 3. 
8. Display Roll_no and Contact_no of all students. 
9. Display student details who belong to Semester 3 and Department ID = 2. 
10. List students whose Department ID is not 1. 
11. Display students whose Contact_no starts with '12'. 
12. Show students ordered by Name in ascending order. 
13. Display students ordered by Semester in descending order. 
14. Find students who are Female and studying in Semester 3. 
15. Display students whose Name contains the word 'Kamal'. 
16. Count the total number of students in the table. 
17. Find the number of students in each department. 
18. Count the number of male and female students separately. 
19. Display Department ID and total students in each department where student count is more than 2. 
20. Find the number of students in each semester, sorted by semester number. 
21. Write a SQL query to display Student Name, Department Name, and Department 
Location for all students. 
22. Display Roll_no, Name, Dept_Name of students who belong to the Electrical department. 
23. Find the total number of students in each department and display Department Name with student 
count. 
24. Display Name, Gender, Dept_Name, Dept_loc of female students whose department is located 
in Barasat. 
 
 
 
 
 
            4               Name of the Faculty: MR. PRANABESH SENGUPTA 
                              Designation and Department: ASSISTANT PROFESSOR & CSS  
                              Brainware University, Kolkata
