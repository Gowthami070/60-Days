use company_db
create view employee_details as
select emp_name,salary,dept_id
from employees;
select * from employee_details;

create view highh_salary as 
select emp_name,salary
from employees
where salary>40000;
select * from highh_salary;
-------------------------------------------------------------

1. Create a view displaying employee ID, name and salary.
2. Create a view displaying employees earning more than 40000.
3. Retrieve all records from the view created in question 2.
4. Create a view displaying employee names and department IDs.
5. Drop the view created in question 4.
Medium
6. Create a view showing employee name, salary and department name using JOIN.
7. Create a view displaying employees whose salary is between 30000 and 60000.
8. Create or replace a view to include employee ID, name, salary and department ID.
9. Update an employee salary through an updatable view.
10. Create a view with WITH CHECK OPTION for employees earning at least 50000.
Advanced
11. Create a view showing department-wise average salary.
12. Create a view showing the number of employees in each department.
13. Create a view displaying employees earning more than their departments average salary.
14. Create a view displaying the highest-paid employee in each department.
15. Create a view joining employees and departments, then retrieve only employees working in the IT department.

------------------------------------------------------------------------------

create view employee_detailss as 
select emp_id,emp_name,salary
from employees;
select * from employee_detailss;

create view higher_salary as 
select * from employees
where salary > 40000;
select * from higher_salary;

create view employees1 as
select emp_name,dept_id
from employees;
select * from employees1;
drop view employees1;
-----------
create view emp_dept as
select 
e.emp_name,
e.salary,
d.dept_name
from employees e
join departments d
on e.dept_id=d.dept_id;
select * from emp_dept;

create view emp_sal as
select *
from employees
where salary between 30000 and 60000;
select * from employees;

create or replace view employee_detailss as 
select emp_id,emp_name,salary,dept_id
from employees;
select * from employee_detailss;

update employee_detailss 
set salary=45000
where emp_id=1;
select * from employee_detailss;

create view emp_Salary as
select * 
from employees
where salary>=50000
with check option;
select * from emp_Salary;
----------------
create view dept_avg_sal as
select dept_id,avg(salary)
from employees
group by dept_id;
select * from dept_avg_sal;

create view emp_cnt as
select dept_id,count(emp_id)
from employees
group by dept_id;
select * from emp_cnt;

create view high_paid_emp as
select dept_id,max(salary)
from employees
group by dept_id;
select * from high_paid_emp;

create view dept_emp as
select e.emp_name,d.dept_name
from employees e
join departments d
on e.dept_id=d.dept_id
where d.dept_name="IT";
select * from dept_emp;












