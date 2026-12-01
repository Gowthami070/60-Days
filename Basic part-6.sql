use company_db;
--------------------------------------------
Part 6: Additional SQL Challenges
31. Find duplicate employee names.
32. Find the department with the highest average salary.
33. Find employees earning more than their departments average salary.
34. Find the top 3 highest-paid employees.
35. Display employee details using CASE WHEN to categorize salaries as High, Medium and Low.
36. Find the employees who joined in the last 6 months.
37. Find the third-highest distinct salary using a subquery.
38. Find employees who share the same salary.
39. Display department-wise employee count and average salary in descending order.
40. Find departments that have no employees.
--------------------------------------------
select emp_name,count(*) as total
from employees
group by emp_name 
having count(*)>1;
select 
	d.dept_name,
	avg(e.salary) as avg_salary
from employees e
inner join departments d
on e.dept_id=d.dept_id
group by d.dept_id,d.dept_name
order by avg_salary desc
limit 1;
SELECT 
    e.emp_name,
    e.salary,
    e.dept_id
FROM Employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM Employees e2
    WHERE e2.dept_id = e.dept_id
);
select 
emp_name, salary 
from employees
order by salary desc
limit 3;
SELECT
    emp_name,
    salary,
    CASE
        WHEN salary >= 70000 THEN 'High'
        WHEN salary >= 40000 THEN 'Medium'
        ELSE 'Low'
    END AS salary_category
FROM Employees;
SELECT emp_name, joining_date
FROM Employees
WHERE joining_date >= CURRENT_DATE - INTERVAL 6 MONTH;
select max(salary)
from employees
where salary <(
	select max(salary)
	from employees
	where salary <(
		select max(salary)
		from employees
	)
);
SELECT emp_name, salary
FROM Employees
WHERE salary IN (
    SELECT salary
    FROM Employees
    GROUP BY salary
    HAVING COUNT(*) > 1
);
SELECT
    d.dept_name,
    COUNT(e.emp_id) AS total_employees,
    AVG(e.salary) AS average_salary
FROM Departments d
INNER JOIN Employees e
ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY average_salary DESC;
SELECT
    d.dept_id,
    d.dept_name
FROM Departments d
LEFT JOIN Employees e
ON d.dept_id = e.dept_id
WHERE e.emp_id IS NULL;