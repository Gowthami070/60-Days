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

