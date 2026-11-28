-- 1. Display all records from STUDENT table
SELECT * FROM STUD_MEMBER;

-- 2. Display Roll_no, Name, and Gender of all students
SELECT Roll_no, Name, Gender FROM STUD_MEMBER;

-- 3. List all students who belong to Department ID = 2
SELECT * FROM STUD_MEMBER WHERE Dept_id = 2;

-- 4. Display details of students studying in Semester 1
SELECT * FROM STUD_MEMBER WHERE Semester = 1;

-- 5. Show names of all female students
SELECT Name FROM STUD_MEMBER WHERE Gender = 'F';

-- 6. Display students whose Gender is Male
SELECT * FROM STUD_MEMBER WHERE Gender = 'M';

-- 7. Find students whose Department ID is 3
SELECT * FROM STUD_MEMBER WHERE Dept_id = 3;

-- 8. Display Roll_no and Contact_no of all students
SELECT Roll_no, Contact_no FROM STUD_MEMBER;

-- 9. Display student details who belong to Semester 3 and Department ID = 2
SELECT * FROM STUD_MEMBER WHERE Semester = 3 AND Dept_id = 2;

-- 10. List students whose Department ID is not 1
SELECT * FROM STUD_MEMBER WHERE Dept_id != 1;

-- 11. Display students whose Contact_no starts with '12'
SELECT * FROM STUD_MEMBER WHERE Contact_no LIKE '12%';

-- 12. Show students ordered by Name in ascending order
SELECT * FROM STUD_MEMBER ORDER BY Name ASC;

-- 13. Display students ordered by Semester in descending order
SELECT * FROM STUD_MEMBER ORDER BY Semester DESC;

-- 14. Find students who are Female and studying in Semester 3
SELECT * FROM STUD_MEMBER WHERE Gender = 'F' AND Semester = 3;

-- 15. Display students whose Name contains the word 'Kamal'
SELECT * FROM STUD_MEMBER WHERE Name LIKE '%Kamal%';

-- 16. Count the total number of students in the table
SELECT COUNT(*) AS Total_Students FROM STUD_MEMBER;

-- 17. Find the number of students in each department
SELECT Dept_id, COUNT(*) AS Student_Count
FROM STUD_MEMBER
GROUP BY Dept_id;

-- 18. Count the number of male and female students separately
SELECT Gender, COUNT(*) AS Student_Count
FROM STUD_MEMBER
GROUP BY Gender;

-- 19. Display Department ID and total students in each department where student count is more than 2
SELECT Dept_id, COUNT(*) AS Student_Count
FROM STUD_MEMBER
GROUP BY Dept_id
HAVING COUNT(*) > 2;

-- 20. Find the number of students in each semester, sorted by semester number
SELECT Semester, COUNT(*) AS Student_Count
FROM STUD_MEMBER
GROUP BY Semester
ORDER BY Semester ASC;

-- 21. Display Student Name, Department Name, and Department Location for all students
SELECT S.Name, D.Dept_name, D.Dept_loc
FROM STUD_MEMBER S
JOIN DEPARTMENT D ON S.Dept_id = D.Dept_id;

-- 22. Display Roll_no, Name, Dept_Name of students who belong to the Electrical department
SELECT S.Roll_no, S.Name, D.Dept_name
FROM STUD_MEMBER S
JOIN DEPARTMENT D ON S.Dept_id = D.Dept_id
WHERE D.Dept_name = 'Electrical';

-- 23. Find total number of students in each department and display Department Name with student count
SELECT D.Dept_name, COUNT(S.Roll_no) AS Student_Count
FROM DEPARTMENT D
LEFT JOIN STUD_MEMBER S ON D.Dept_id = S.Dept_id
GROUP BY D.Dept_id, D.Dept_name;

-- 24. Display Name, Gender, Dept_Name, Dept_loc of female students whose department is located in Barasat
SELECT S.Name, S.Gender, D.Dept_name, D.Dept_loc
FROM STUD_MEMBER S
JOIN DEPARTMENT D ON S.Dept_id = D.Dept_id
WHERE S.Gender = 'F' AND D.Dept_loc = 'Barasat';
