create database collegedb1;
use collegedb1;

-- student table
create table student(
	student_id int primary key,
	name varchar(50),
	age int,
	gender varchar(10),
	city varchar(50),
	marks int,
	dept_id int
);
desc student;

-- department table
create table department(
	dept_id int primary key,
	dept_name varchar(50)
);

-- employee table
create table employee(
	emp_id int primary key,
	emp_name varchar(50),
	salary int,
	city varchar(50),
	dept_id int,
	manager_id int
);










