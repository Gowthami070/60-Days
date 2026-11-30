use company_db;
------------------------------------------------
Part 5: Subqueries & Advanced Basic Queries
29. Find employees whose salary is greater than the average salary of all employees.
30. Find the second-highest salary without using LIMIT or TOP.
------------------------------------------------
select emp_name,salary 
from employees
where salary>(
	select 
    avg(salary) 
    from employees
);
select max(salary) as maximum_salary
from employees
where salary<(
	select max(salary)
	from employees
);
