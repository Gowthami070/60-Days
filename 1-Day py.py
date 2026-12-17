#1,Q1. Basic input and output
'''
name=input("enter the name:")
age=int(input("enter the age:"))
city=input("Enter the city:")
print("Name :",name)
print("Age :",age)
print("City :",city)
'''
#2.Q2. Arithmetic operations
'''
a=int(input("enter the num:"))
b=int(input("enter the num:"))
print("Addition =",a+b)
print("Subtraction =",a-b)
print("Multiplication =",a*b)
print("Division =",a/b)
print("floor division =",a//b)
print("Modulus =",a%b)
'''
#Q3. Swap two numbers
'''
a=11
b=20
temp=a
a=b
b=temp
print("A =",a)
print("B =",b)
'''
#
'''
a=11
b=20
a,b=b,a
print("A =",a)
print("B =",b)
'''
#Q4. Reverse a two-digit or multi-digit number
'''
n=1234
rev=0
while n>0:
    dig=n%10
    rev=rev*10+dig
    n//=10
print("Reverse =",rev)
'''
#Q5. Calculate student marks
'''
marks=[80,70,95,65,59]
sum=0
count=0
for i in marks:
    sum+=i
    count+=1
print("Total =",sum)
avg=sum/count
print("Average =",avg)
percent=(sum/500)*100
print("Percentage =",percent)
'''
#Q6. Convert data types
'''
num=input("Enter the number:")
print("Interger :",int(num))
print("Float :",float(num))
print("Boolean :",bool(num))
'''












































