#Level 1 – Basic

'''
Q1. Write a program to check whether a number is positive.

Q2. Write a program to check whether a number is negative or zero.

Q3. Write a program to check whether a number is even or odd.

Q4. Write a program to check whether a person is eligible to vote (age >= 18).

Q5. Write a program to find the greatest of two numbers.

Q6. Write a program to check whether a number is divisible by 5.

Q7. Write a program to check whether a person is eligible for a driving license (age >= 18).

Q8. Write a program to check whether a given character is a vowel or consonant.

Q9. Write a program to check whether a number is a multiple of both 3 and 5.

Q10. Write a program to check whether a student passed or failed (passing marks = 35).
'''
#1
'''
n=int(input("Enter the number:"))
if n>0:
    print("Positive")
else:
    print("Negative")
'''
#2
'''
n=int(input("Enter the number:"))
if n<0:
    print("Negative")
else:
    print("Zero")
'''
#3.
'''
n=int(input("enter the number:"))

if n%2==0:
    print("even")
else:
    print("Odd")
'''
#4.
'''
age=int(input("Enter the age:"))

if age>=18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
'''
#5
'''
a=int(input("enter the number:"))
b=int(input("Enter the number:"))
if a>b:
    print(a,"is greater")
else:
    print(b,"is greater")
'''
#6
'''
n=int(input("enter the number:"))
if n%5==0:
    print(n,"is divisible by 5")
else:
    print(n, "is not divisible by 5")
'''
#7.
'''
age=int(input("Enter the age:"))
if age>=18:
    print("Eligible for driving license")
else:
    print("not eligible for driving license")
'''
#8.
'''
char=input("enter the character:")
if char in 'AEIOUaeiou':
    print("Character is vowel")
else:
    print("character is consonent")
'''
#9.
'''
n=int(input("enter the number:"))
if n%3==0 and n%5==0:
    print("num multiple by 3 and 5")
else:
    print("num is not divisible by 3 and 5")
'''
#10.
'''
marks=int(input("enter the marks:"))
if marks>=35:
    print("Passed")
else:
    print("Failed")
'''

#------------------------------------------------------------------------------#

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

age=int(input("Enter the age:"))
salary=int(input("enter the salary:"))
credit_score=int(input("Enter the credit score:"))
if age >=21 and salary >=25000 and credit_score>=700:
    print("Person is eligible for loan")
else:
    print("Person not eligible for loan")




































