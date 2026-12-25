use company_db;

1. Find the total number of employees.
2. Find the maximum salary.
3. Find the minimum salary.
4. Calculate the total salary of all employees.
5. Calculate the average salary.
Medium
6. Find the number of employees in each department.
7. Find the average salary of each department.
8. Find the maximum salary in each department.
9. Find the total salary paid to each department.
10. Display departments having more than 2 employees.
Advanced
11. Display departments whose average salary is greater than 35000.
12. Find departments having total salary greater than 80000.
13. Find the average salary of employees from Hyderabad in each department.
14. Display cities having more than one employee.
15. Find departments where the minimum salary is greater than 30000.

-----------------------------------------------------------------------
select count(*) from employee;
select max(salary) from employee;
select min(salary) from employee;
select sum(salary) from employee;
select avg(salary) from employee;
select department,count(*) from employee
group by department;
select department,avg(salary) from employee
group by department;
select department,max(salary) from employee
group by department;
select department,sum(salary) from employee
group by department;
select department,count(*) as employee_cnt from employee
group by department
having employee_cnt>2;
select department,avg(salary) as average_salary from employee
group by department
having average_salary>35000;
select department,sum(salary) as total_salary from employee
group by department
having total_salary >80000;
select department,avg(salary) from employee
where city='Hyderabad'
group by department;
select city,count(*) as employee_cnt
from employee
group by city
having employee_cnt > 1;
select department,min(salary) as minimum_salary from employee
group by department
having minimum_salary > 30000;