				----JOINS---------

1. Display employee names and department names using INNER JOIN.
2. Display all employees and their department names using LEFT JOIN.
3. Display all departments and their employees using RIGHT JOIN.
4. Display employee names and salaries with their department names.
5. Display employees who belong to the IT department.
Medium
6. Find the total salary paid by each department.
7. Find the average salary of each department.
8. Display departments having more than one employee.
9. Display employees whose department name is Finance.
10. Find employees who do not belong to any department.
Advanced
11. Display departments that have no employees.
12. Find the highest-paid employee in each department.
13. Display employees earning more than their departments average salary.
14. Display employee and manager names using SELF JOIN.
15. Find the second-highest salary in each department.

------------------------------------------------------------------------------------------
use company_db;

select 
e.emp_name,
d.dept_name
from employees e
inner join departments d
on e.dept_id=d.dept_id;

select 
e.emp_name,
d.dept_name
from employees e
left join departments d
on e.dept_id=d.dept_id;

select 
d.dept_name,
e.emp_name
from departments d
right join employees e
on d.dept_id=e.dept_id;

select 
e.emp_name,
e.salary,
d.dept_name
from employees e
inner join departments d
on e.dept_id=d.dept_id;

select 
e.emp_name,
d.dept_name
from employees e
inner join departments d
on e.dept_id = d.dept_id
where d.dept_name ='IT';

select 
sum(e.salary),
d.dept_name
from employees e
inner join departments d
on e.dept_id = d.dept_id
group by d.dept_name;

select
avg(e.salary),
d.dept_name
from employees e
inner join departments d
on e.dept_id = d.dept_id
group by d.dept_name;

select 
count(e.emp_id),
d.dept_name
from employees e
join departments d
on e.dept_id = d.dept_id
group by d.dept_name
having count(e.emp_id)>1;

select 
e.emp_name,
d.dept_name
from employees e
join departments d
on e.dept_id=d.dept_id
where d.dept_name='Finance';

select 
e.emp_name,
d.dept_name
from employees e
left join departments d
on e.dept_id=d.dept_id
where d.dept_name is null;

select 
d.dept_name,
e.emp_id
from departments d
left join employees e
on d.dept_id=e.dept_id
where e.emp_id is null;

select
d.dept_name,
max(e.salary) as highest_salary
from departments d 
left join employees e
on d.dept_id=e.dept_id
group by d.dept_name
order by highest_salary desc;

select 
e.emp_name,
m.emp_name
from employees e
left join employees m
on e.emp_id=m.emp_id;

select
d.dept_name,
max(e.salary) as highest_salary
from departments d 
left join employees e
on d.dept_id=e.dept_id
group by d.dept_name
order by highest_salary desc
limit 1 offset 1;



