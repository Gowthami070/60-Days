#Level 3 – Advanced

'''
Q1. Write a program to check whether a number is a three-digit number and whether it is divisible by 7.

[ ] Q2. Create a username and password login system with three possible outcomes: successful login, incorrect password and incorrect username.

[ ] Q3. Calculate income tax using progressive tax slabs. Define and document your own slab rates.

[ ] Q4. Determine the type of roots of a quadratic equation using its discriminant.

[ ] Q5. Check whether a given date is valid (day, month and year).

[ ] Q6. Create an ATM simulation: check PIN, account balance, withdrawal amount and sufficient balance.

[ ] Q7. Calculate a student's result using marks in five subjects: check individual pass marks, total percentage and grade.

[ ] Q8. Find the second largest among three numbers without using sorting.

[ ] Q9. Create a ticket pricing system based on age, day of the week and membership status.

[ ] Q10. Create a shopping discount system based on purchase amount and membership type.
'''
#1.
'''
n=input("enter the number:")
if len(n)==3:
    if int(n)%7==0:
        print("Number divisible by 7")
    else:
        print("Number not divisible by 7")
else:
    print("oops!!!!!!!!!!!...")
    print("Number length must be 3 ") 
'''
#2.
'''
name='Gowthami'
pass1='12345'
username=input("Enter the username:")
password=input("Enter the password:")
if name==username and pass1==password:
    print("Login successful")
elif name!=username:
        print("Incorrect username")
elif pass1!=password:
        print("Incorrect password")
else:
    print("Incorrect password and username")
'''
#5.
'''
max_days=0
date=int(input("enter the date:"))
month=int(input("enter the month:"))
year=int(input("enter the year:"))
if year<1 or month<1 or month >12 or date<1:
    print("Invalid date choose the correct one:")
elif month in(1,3,5,7,8,10,12):
    max_days=31
elif month in(4,6,9,11):
    max_days=30
elif month==2:
    if (year%4==0 and year%100!=0) or (year%400==0):
        max_days=29
    else:
        max_days=28
if date<=max_days:
    print(date,'-',month,'-',year)
else:
    print("All the fields are incorrect")
    '''
#6.
'''
print("Welcome to ATM Machine")
pin1=12345
account_balance=20000
pin=int(input("enter the pin:"))
if pin1==pin:
      choose=input("Enter the option (withdraw,balance check):")
      if choose=='withdraw':
        if account_balance>5000:
            amount=int(input("Enter the amount:"))
            balance=account_balance-amount
            print('Withdraw successful')
            print("The remaining balance is:",balance)
        else:
          print("Unable to withdraw the amount because the amount is insuffient")
      elif choose=='balance_check':
          print("The account balance is:",balance)   
else:
    print("Incorrect pin")
'''
#7.
'''
mark_sum=0
result=[34,86,98,79,99]
for i in result:
    if i>34:
        mark_sum+=i
        percentage=(mark_sum/600)*100
print("Percentage=",percentage)

if percentage>=90:
            print("Grade A")
elif percentage>=80:
            print("Grade B")
elif percentage >60:
            print("Grade C")
else:
            print("Grade D")

    '''
#8
'''
marks=[98,79,99]
first=second=third=float('-inf')
for i in marks:
    if i>first:
        third=second
        second=first
        first=i
    elif i>second and i>third and i!=first and i!=third:
        second=i
print("Second:",second)
'''
#9.

