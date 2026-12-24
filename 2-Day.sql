use company_db;
ALTER TABLE employee
ADD COLUMN email VARCHAR(100);

UPDATE employee
SET email = 'ravi@gmail.com'
WHERE emp_id = 1;

UPDATE employee
SET email = 'priya@gmail.com'
WHERE emp_id = 2;

UPDATE employee
SET email = NULL
WHERE emp_id IN (3, 4, 5, 6, 7, 8, 9, 10);

Q1. Find employees whose department is IT and salary is greater than 35000.

Expected: Arun, Meena, Dev.

Q2. Find employees who belong to HR or Finance.

Expected: 6 employees.

Q3. Find employees whose salary is not equal to 30000.

Constraint: Use != or <>.

Expected: 9 employees.

Q4. Find employees whose salary is between 25000 and 40000.

Expected: 7 employees.

Q5. Find employees whose city is Hyderabad or Chennai.

Constraint: Use IN.

Expected: 8 employees.
Medium – Q6 to Q10
Q6. Find employees whose names start with 'A'.

Expected:
Arun
Asha


Q7. Find employees whose names end with 'a'.

Expected:
Sneha
Neha


Q8. Find employees whose names contain the letter 'e'.

Expected:
Sneha
Meena
Neha


Q9. Find employees whose email is NULL.

Expected: 8 employees.

Q10. Find employees whose salary is greater than 30000 and who are not from Hyderabad.

Expected:
Priya
Meena
Dev


Advanced – Q11 to Q15
Q11. Find employees working in IT or HR whose salary is greater than 35000.

Expected:
Arun
Kiran
Meena
Dev


Q12. Find employees whose names have exactly four characters.

Hint: Use LIKE with underscores.

Expected:
Ravi
Arun
Asha
Neha


Q13. Find employees whose salary is not between 30000 and 45000.

Remember: NOT BETWEEN excludes the inclusive range.

Expected: 3 employees.

Q14. Find employees who are from Hyderabad, work in Finance and earn less than 40000.

Expected:
John
Neha


Q15. Find employees who satisfy either of these conditions:
- Department is IT and salary is greater than 45000.
- Department is HR and city is Hyderabad.
Expected:
Kiran
Meena
Dev

--------------------------------------------------------------------
select * from employee 
where department='IT'
and salary>35000;
select * from employee 
where department in('HR','Finance');
select * from employee
where salary!=30000;
select * from employee 
where salary between 25000 and 40000;
select * from employee
where city in('Hyderabad','Chennai');

select * from employee 
where emp_name like 'A%';
select * from employee
where emp_name like '%a';
select * from employee
where emp_name like '%e%';
select * from employee 
where email is null;
select * from employee
where salary>30000
and city!='Hyderabad';

select * from employee 
where department in('IT','HR')
and salary >35000;
select * from employee
where emp_name like '____';
select * from employee 
where salary not between 30000 and 45000;
select * from employee
where city='Hyderabad'
and department='Finance'
and salary<40000;
select * from employee
where (department ='IT' and salary>45000)
or (department ='HR' and city='Hyderabad');