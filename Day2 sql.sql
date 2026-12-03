use JobPreparation;
INSERT INTO employees
(emp_id, emp_name, age, salary, city)
VALUES
(11, 'Meena', 24, 29000, 'Vijayawada');
------------------------------------------
Display all employees.	11 rows
2	Display employee names and salaries.	
3	Find employees earning more than 35000.	
4	Find employees aged between 25 and 28.	
5	Find employees working in IT or HR.	
6	Find employees whose names start with S.	Sneha, Swathi
7	Display Hyderabad employees, highest salary first.	
8	Find employees whose salary is not equal to 30000.	
9	Find employees whose city is neither Hyderabad nor Chennai.	
10	Display unique department names.
-------------------------------------------------
select * from employees;
select emp_name,salary from employees;
select emp_name from employees where salary>35000;
select emp_name from employees where age between 25 and 28;
select emp_name from employees where department ='IT' or 'HR';
select emp_name from employees where emp_name like 's%';
select emp_name,salary from employees where city='Hyderabad' order by salary desc;	
select emp_name from employees where salary!=30000;	
select emp_name,city from employees where city='Hyderabad' or city='Chennai';
select distinct department from employees;