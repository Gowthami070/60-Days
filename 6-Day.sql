					-- case when statements--


1. Display employee names and categorize their salary as High or Low. Use 50,000 as the threshold.
2. Display employee names and classify salaries as:
   - Above 60,000 – Senior
   - 30,000 to 60,000 – Mid-Level
   - Below 30,000 – Junior
3. Display employee names and show Eligible if salary is greater than or equal to 40,000, otherwise Not Eligible.
4. Display department names using department IDs and CASE.
5. Display employee names and categorize their salary as Even Salary or Odd Salary based on the salary amount.
Medium
6. Count how many employees have salaries above and below 50,000 using CASE.
7. Calculate total salary paid to employees whose salary is greater than or equal to 50,000 using CASE and SUM.
8. Display employee names and sort them by salary category: High, Medium, Low.
9. Display employee names, salary, and bonus:
   - Salary above 60,000 → 10% bonus
   - Salary above 30,000 → 5% bonus
   - Otherwise → 2% bonus
10. Count employees department-wise, showing separate counts for salary above and below 50,000.
Advanced
11. Display department-wise High, Medium, and Low salary employee counts in one query.
12. Display employee names and classify them as Top Earner if their salary is greater than the average salary of all employees; otherwise Regular.
13. Find the highest-paid employee in each department using a subquery and CASE to classify the employee.
14. Use CASE with a subquery to display whether each employee earns more than their departments average salary.
15. Write a query to display employee name, salary, department name, and salary grade using CASE, with employees earning the most shown as A, the next group as B, and the rest as C.

------------------------------------------------------------------------------------------------------

use company_db;
select emp_name,salary,
	case
		when salary>=50000 then 'High'
		else 'Low'
	end as salary_category
from employees;

select emp_name,
	case
		when salary >60000 then 'Senior'
        when salary >=30000 then 'Mid-Level'
        else 'Junior'
	end as salary_category
from employees;

select emp_name,
	case
		when salary>=40000 then 'Eligible'
        else 'Not Eligible'
	end as emp_category
from employees;

select dept_id,
	case dept_id
		when 101 then 'IT'
        when 102 then 'HR'
        when 103 then 'Finanace'
        when 104 then 'sales'
        else 'Marketing'
	end as dept_category
from departments;

select emp_name,
	case
		when salary % 2=0 then 'Even salary'
        else 'Odd salary'
	end as salary_category
from employees;
select 
	count(case when salary>=50000 then 1 end) as high_salary_count,
    count(case when salary<50000 then 1 end) as low_salary_count
from employees;
select 
	sum(case when salary>=50000 then 1 else 0 end)as high_salary_sum,
	sum(case when salary<50000 then 1 else 0 end)as low_salary_sum
from employees;
select emp_name,salary
from employees
order by
	case
		when salary>=60000 then 'High'
        when salary>=30000 then 'Medium'
        else 'Low'
	end;
select emp_name,salary ,
	case 
		when salary>60000 then salary*0.10
        when salary>30000 then salary*0.05
        else salary*0.02
	end as salary_bonus
from employees;
















