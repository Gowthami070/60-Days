1. Find employees earning more than the average salary.
2. Find employees earning less than the average salary.
3. Find employees earning more than Ravi.
4. Find employees working in the same departments as employees from Hyderabad.
5. Find employees having the maximum salary.
Medium
6. Find employees earning more than the average salary of their department.
7. Find employees working in departments where the total salary is greater than 80000.
8. Find employees earning more than at least one HR employee using ANY.
9. Find employees earning more than all HR employees using ALL.
10. Find departments where employees from Hyderabad do not work using NOT EXISTS.
Advanced
11. Find the second-highest salary using a subquery.
12. Find the third-highest distinct salary using a subquery.
13. Find employees who earn the highest salary in their department.
14. Find departments whose average salary is greater than the companys overall average salary.
15. Find employees whose salary is greater than the average salary of all employees in their city.

----------------------------------------------------------------------------------------------------------------------

use company_db;
select * from employees
where salary >(
	select avg(salary)
    from employees
);

select * 
from employees
where salary <(
	select avg(salary)
    from employees
);

select *
from employees
where salary >(
	select salary
    from employees
    where emp_name='Ravi'
);

select *
from employees
where dept_id in(
	select dept_id
    from employees
    where city='Hyderabad'
);
select *
from employees
where salary =
	(select max(salary)
    from employees
);
select * from employees;

SELECT emp_id, emp_name, department, salary
FROM employees e
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
    WHERE department = e.department
);
select *
from employees
where salary >any(
	select  * 
    from departments
	where 'department'='HR'
);










