#Level 2 – Intermediate
'''
Q1. Find the greatest among three numbers.

Q2. Check whether a given year is a leap year.

Q3. Accept marks and print the grade: A (90–100), B (75–89), C (50–74), D (35–49), Fail (below 35).

Q4. Check whether a character is an uppercase letter, lowercase letter, digit or special character.

Q5. Check whether a triangle is valid using its three sides.

Q6. Check whether a triangle is equilateral, isosceles or scalene.

Q7. Create a simple calculator using two numbers and an operator (+, -, *, /).

Q8. Check whether a number is divisible by 2, 3, both or neither.

Q9. Calculate electricity bill based on units using slab rates that you define.

Q10. Check whether a person is eligible for a loan based on age, salary and credit score.
'''
#1.
'''
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print("b is greater")
else:
    print("c is greater")
'''
#2.
'''
year=int(input("enter the year:"))
if (year%4==0 and year%100!=0) or year %400==0:
    print(year,"is leap year")
else:
    print(year,"is not  leap year")

'''
#3.
'''
marks=int(input("Enter the number:"))
if marks>100:
    print("Invalid marks")
elif marks>=90:
    print("A grade")
elif marks>=75:
    print("B grade")
elif marks>=50:
    print("C grade")
elif marks>=35:
    print("D grade")
else:
    print("Fail")
'''
#4.
'''
char=input("Enter the number:")
if char.isupper():
    print("Uppercase character")
elif char.islower():
    print("Lowercase character")
elif char.isdigit():
    print("Digit")
else:
    print("Special character")
    '''
#5.
'''
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))
if a+b>c and b+c>a and c+a>b :
    print("Its valid triangle")
else:
    print("Its not a valid triangle")
    '''
#6.
'''
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))
if a==b==c:
    print("Equilateral")
elif a==b or b==c or c==a:
    print("Isosceles")
elif a!=b and b!=c and c!=a:
    print("Scalene")
    '''
#7.
'''
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
operator=input("Enter the operator (+,-,*,/):")
if operator=='+':
    print("The addition is :",a+b)
elif operator=='-':
    print("The subtraction is :",a-b)
elif operator == '*':
    print("The multiplication is :",a*b)
elif operator == '/':
    print("The division is :",a/b)
else:
    print("Invalid operator")
    '''
#8.
'''
n=int(input("Enter the number:"))
if n%2==0 and n%3==0:
    print("Number divisible by 2 and 3")
elif n%2==0:
    print("Number divisible by 2")
elif n%3==0:
    print("Number divisible by 3")
else:
    print("Number is not divisible 2 and 3")
'''
#9
'''
units=int(input("enter the no.of units:"))
if units<0:
    print("Invalid units")
elif units<=100:
    bill=units*2
    print("The bill =",bill)
elif units <= 200:
    bill=(100*2)+((units-100)*3)
    print("The bill=",bill)
elif units<=300:
    bill=(100*2)+(100*3)+((units-200)*5)
    print("The bill = ",bill)
elif units>300:
    bill=(100*2)+(100*3)+(100*5)+((units-300)*7)
    print("The bill=",bill)
'''

#10.
'''
age=int(input("Enter the age:"))
salary=int(input("enter the salary:"))
credit_score=int(input("Enter the credit score:"))
if age >=21 and salary >=25000 and credit_score>=700:
    print("Person is eligible for loan")
else:
    print("Person not eligible for loan")
'''




































