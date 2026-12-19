#1. Print numbers from 1 to 100 using a loop.
'''
for i in range(1,101):
    print(i)
'''
#2. Print all even numbers between 1 and 50.
'''
for i in range(2,51,2):
    print(i)
'''
        #or
'''
for i in range(1,51):
    if i%2==0:
        print(i)
'''
#3. Find the sum of all odd numbers between 1 and 100.
'''
even_sum=0
odd_sum=0
for i in range(1,101):
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i
print("Even sum =",even_sum)
print("Odd sum =",odd_sum)
'''
#4. Print the multiplication table of a number entered by the user.
'''
n=int(input("enter:"))
for i in range(1,11):
    print(n, 'x', i,'=', n*i)
'''
#5. Find the factorial of a number.
'''
n=int(input("enter :"))
fact=1
for i in range(1,n+1):
    fact*=i
print("factorial =",fact)
'''
#6. Reverse a number using a while loop.
'''
n=12345
rev=0
while n>0:
    dig=n%10
    rev=rev*10+dig
    n=n//10
print("Reversed num =",rev)
'''
        #or
'''
n='12345'
rev=0
for i in n:
    if int(n)>0:
        dig=int(n)%10
        rev=rev*10+dig
        n=int(n)//10
print("Reversed num =",rev)
'''
#7. Count the number of digits in a number.
'''
n=12345
count=0
while n>0:
    count+=1

    n=n//10
print("count =",count)
'''
        #or
'''
n='12345'
count=0
for i in n:
    #if int(n)>0:
        count+=1
print(count)
'''
#8. Find the sum of digits of a number.
'''
n='12345'
total=0
for i in n:
    if int(i)>0:
        total+=int(i)
print("Total =",total)
'''
#9. Check whether a number is prime.
'''
n=int(input("enter the number:"))
for i in range(2,n+1):
    if n%2==0:
        print("Not prime")
        break
else:
        print("Prime")

'''
        # or
'''
n=int(input("enter the number:"))
for i in range(2,n//2):
    if n%2==0:
        print("Not prime")
        break
else:
        print("Prime")
'''
#10. Check whether a number is an Armstrong number.
'''
n=153
total=0
digits=str(n)
power=len(digits)
for i in digits:
    total=total+int(i)**power
if n==total:
    print("Armstrong")
else:
    print("Not a armstrong")
'''
#11. Print all prime numbers between 1 and 100.
'''
for n in range(2,101):
    is_prime=True
    for i in range(2,n//2):
        if n%i==0:
            is_prime=False
            break
    if is_prime:
        print(n,end=" " )
'''
#12. Check whether a number is a palindrome without converting it into a string.
'''
n=121
pal=0
temp=n
while temp>0:
    digit=temp%10
    pal=pal*10+digit
    temp=temp//10
if n==pal:
    print("Palindrome")
else:
    print("Not a palindrome")
    
'''
#13. Find the second-largest digit in a number.
'''
nums=[34,87,45]
largest=second=float('-inf')
for i in nums:
    if i>largest:
        second=largest
        largest=i
    elif i>second and i!=largest:
        second=i
print("Second largest =",second)
'''
#14. Print this pattern:
'''
for i in range(1,6):
    for j in range(1,i+1):
        print('*',end="")
    print()
'''
#15. Print this pattern:
'''
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()
'''


























