#Q1. Positive, negative or zero
'''
n=int(input("enter the number:"))
if n>0:
      print("Positive")
elif n<0:
    print("Negative")
elif n==0:
    print("Zero")
'''
#Q2. Even or odd
'''
n=int(input("enter the number:"))
if n%2==0:
    print("even")
else:
    print("Odd")
'''
#Q3. Find the greatest of two numbers
'''
a=int(input("enter the number:"))
b=int(input("enter the number:"))
if a>b:
    print(a,"is grater than b")
else:
    print(b,"is grater than a")
'''
#Q4. Check voting eligibility
'''
age=int(input("enter the age:"))
if age>=18:
    print("eligible to vote")
else:
    print("Not eligible")
'''
#Q5. Check whether a number is divisible by both 5 and 11.
'''
n=int(input("enter the number:"))
if n%5==0 and n%11==0:
    print("Divisible by both 5 and 11")
else:
    print("Not Divisible")
'''
#Q6. Find the greatest among three numbers.
'''
a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
if a>b and a>c:
    print("Greatest:",a)
elif b>a and b>c:
    print("Greatest:",b)
else:
    print("Greatest:",c)
'''
#Q7. Student grading system
'''
marks=int(input("enter the marks:"))
if marks >= 90:
    print("Grade A")
elif marks >=80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 50:
    print("Grade D")
else:
    print("Fail")
'''
#Q8. Leap year or not
'''
year=int(input("Enter the year:"))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("Leap year")
else:
    print("Not a leap year")
'''
#Q9. Electricity bill calculation
'''
units=int(input("enter the units:"))
if units<=100:
    bill=units*2
    print("Bill =",bill)
elif units<=200:
    bill=(100*2)+(units-100)*3
    print("Bill =",bill)
elif units>200:
    bill=(100*2)+(100*3)+(units-200)*5
    print("Bill =",bill)
'''
#Q10. Check character type
'''
char=input("enter the character:")
if char.isupper():
    print("Uppercase alphabet")
elif char.islower():
    print("Lowercase alphabet")
elif char.isdigit():
    print("Digit")
else:
    print("Special")
'''
#Q11. Triangle validity
'''
a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
if a+b>c and b+c>a and c+a>b:
    print("Valid triangle")
else:
    print("Invalid triangle")
'''
#Q12. Triangle classification
'''
a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
if a==b==c:
    print("Equilateral")
elif a==b or b==c or c==a:
    print("Isosceles")
else:
    print("Scalene")
'''
#Q13. Login authentication
'''
username=input("enter the username:")
password=input("enter the password:")
if username=='admin' and password=='python123':
    print("Login successful")
else:
    print("Invalid Credentials")
'''
#Q14. Find the second greatest among three distinct numbers.
'''
a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
'''
#Q15. ATM withdrawal validation
'''
balance=10000
withdraw=int(input("Enter the amount:"))
if withdraw>0 and withdraw%100==0 and withdraw<10000:
    remaining=balance-withdraw
    print("Withdraw successful")
    print("Remaining balance: ",remaining)
else:
    print("Withdraw is not possible")
'''












































