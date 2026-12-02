create database JobPreparation;
use JobPreparation;

-- crating table
create table employees(
	emp_id int primary key,
	emp_name varchar(50) not null,
	age int,
	department varchar(50),
	salary decimal(10,2),
	city varchar(30)
);
desc employees;

-- insering values
INSERT INTO employees VALUES
(1, 'Ravi', 25, 'IT', 35000, 'Hyderabad'),
(2, 'Priya', 27, 'HR', 30000, 'Chennai'),
(3, 'Kiran', 24, 'IT', 40000, 'Hyderabad'),
(4, 'Sneha', 26, 'Finance', 45000, 'Bangalore'),
(5, 'Arun', 29, 'HR', 28000, 'Chennai'),
(6, 'Divya', 23, 'IT', 32000, 'Hyderabad'),
(7, 'Rahul', 28, 'Finance', 50000, 'Mumbai'),
(8, 'Pooja', 25, 'Marketing', 27000, 'Pune'),
(9, 'Naveen', 30, 'IT', 55000, 'Bangalore'),
(10, 'Swathi', 26, 'Marketing', 33000, 'Hyderabad');

-------------------------------------------------
Display all employee records.
Display only employee names and salaries.
Find employees whose salary is greater than 35,000.
Find employees whose age is between 25 and 28.
Display employees working in IT or HR.
Find employees whose names start with 'S'.
Display employees from Hyderabad, ordered by salary descending.
Find employees whose salary is not equal to 30,000.
-------------------------------------------

select * from employees;
select emp_name,salary from employees;
select emp_name,salary from employees where salary>35000;
select emp_name,age from employees where age between 25 and 28;
select emp_name,department from employees where department='IT'
								or department = 'HR';
select emp_name from employees where emp_name like 'S%';
select emp_name,salary,city from employees where city='Hyderabad'
order by salary desc;
select emp_name,salary from employees where salary !=30000;
SELECT * FROM employees WHERE salary = NULL;