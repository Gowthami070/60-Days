select name,marks from student;
select age from student where age>20;
update student
set marks=90 
where name='Ravi';
select * from student;
delete from student
where student_id=5;
alter table student
add email varchar(100);
alter table student
modify column email varchar(200) not null;
alter table student
rename column name to student_name;
delete from student;
drop table student;
drop database collegedb1;