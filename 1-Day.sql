create database company_db;
use company_db;
CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50)
);

CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    salary DECIMAL(10,2),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);
INSERT INTO departments VALUES
(101, 'IT'),
(102, 'HR'),
(103, 'Finance'),
(105, 'Marketing');

INSERT INTO departments VALUES (104, 'Sales');

INSERT INTO employees VALUES
(1, 'Ravi', 40000, 101),
(2, 'Priya', 30000, 102),
(3, 'Arun', 50000, 103),
(4, 'Sneha', 45000, 104),
(5, 'Kiran', 28000, NULL);


CREATE TABLE staff (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    manager_id INT
);

INSERT INTO staff VALUES
(1, 'Ravi', NULL),
(2, 'Priya', 1),
(3, 'Arun', 1),
(4, 'Sneha', 2);
-------------------------------------------------------

select * from employee;
select emp_name,salary from employee;
select * from employee where salary>35000;
select * from employee where department='IT';
select * from employee where age <=25;
select distinct department from employee;
select salary from employee order by salary desc;
select emp_name,salary from employee order by salary desc limit 3;
select emp_name,salary,city from employee where city ='Hyderabad' and salary>35000;