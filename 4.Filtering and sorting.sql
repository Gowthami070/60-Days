Level 2 – Filtering and Sorting
Topics: WHERE, AND, OR, NOT, IN, BETWEEN, LIKE, ORDER BY, DISTINCT, LIMIT.
1. Display students who belong to Hyderabad.
2. Display students whose marks are greater than 80.
3. Display students whose age is between 20 and 22.
4. Display students who belong to either Hyderabad or Chennai.
5. Display students who are not from Mumbai.
6. Display students whose marks are not equal to 75.
7. Display students whose names start with 'A'.
8. Display students whose names end with 'i'.
9. Display students whose names contain the letter 'a'.
10. Display students whose marks are between 70 and 90.
11. Display students in descending order of marks.
12. Display students in ascending order of age.
13. Display unique cities from the Student table.
14. Display the top three students based on marks.
15. Display students whose names start with either 'A' or 'R'.

------------------------------------------------------------------------

use collegedb1;
select * from student where city='Hyderabad';
select * from student where marks>80;
select * from student where age between 20 and 22;
select * from student where city in('Hyderabad' or 'chennai');
select * from student where city!='Mumbai';
select * from student where marks!=75;
select name from student where name like 'A%';
select name from student where name like '%i';
select name from student where name like '%a%';
select * from student where marks between 70 and 90;
select name,marks from student order by marks desc;
select name,age from student order by age asc;
select distinct city from student;
select name,marks from student order by marks desc limit 3;
select * from student where name like 'A%' or 'R%';