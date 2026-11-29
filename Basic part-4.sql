use company_db;

----------------------------------------------
Part 4: SQL Joins
23. Display employee names along with their department names using INNER JOIN.
24. Display all departments, including departments that have no employees, using LEFT JOIN.
25. Display all employees and their department details using LEFT JOIN.
26. Display employee names along with their project names.
27. Find employees who are not assigned to any project.
28. Display employee names along with their manager names using SELF JOIN.
-----------------------------------------------
SELECT 
    e.emp_name,
    d.dept_name
FROM Employees e
INNER JOIN Departments d
ON e.dept_id = d.dept_id;
select 
	e.emp_name,
	d.dept_name 
from departments d
left join employees e
on d.dept_id=e.emp_id;
select 
	e.emp_name,
	d.dept_name,
	d.location
from employees e
left join departments d
on e.emp_id=d.dept_id;
select 
	e.emp_name,
	p.project_name
from employees e
inner join projects p
on e.emp_id=p.emp_id;
select 
	e.emp_id,
	e.emp_name
from employees e
left join projects p
on e.emp_id=p.emp_id
where p.project_id is null;
select 
	e.emp_name as employee,
	m.emp_name as manager 
from employees e
left join employees m
on e.manager_id=m.emp_id;