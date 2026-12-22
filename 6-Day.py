#1. Write a function to add two numbers.
'''
def add(a,b):
    return a+b
res=add(10,20)
print("Addition =",res)
'''
#2. Write a function to check whether a number is even or odd.
'''
def even_odd_check(n):
    if n%2==0:
        return "Even"
    return "Odd"
n=int(input("enter the num:"))
res=even_odd_check(n)
print("The number is", res)
'''
#3. Write a function to find the greatest of three numbers.
'''
def greatest_num(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=c and b>=a:
        return b
    else:
        return c

res=greatest_num(5,7,3)
print("Greatest number is =",res)
'''
#4. Write a function to calculate the factorial of a number.
'''
def fact(n):
        if n<0:
            return "factorial is not defined for negative nums"
        res=1
        for i in range(1,n+1):
            res*=i
        return res
res=fact(5)
print("Factorial =",res)
'''
#5. Write a function to check whether a string is a palindrome.
'''
def pal(n):
    n=n.lower()
    rev=""
    for char in n:
        rev=char+rev
    if n==rev:
        return "Palindrome"
    return "Not a palindrome"

res=pal("madam")
print(res)
'''
#6. Write a function to find the sum of digits of a number.
'''
def sum_digits(n):
    n=abs(n)
    sums=0
    while n>0:
        dig=n%10
        sums=sums+dig
        n=n//10
    return sums

res=sum_digits(1234)
print("sum =",res)
'''
#7. Write a function to check whether a number is prime.
'''
def prime_check(n):
    for i in range(2,(n//2)+1):
        if n%i==0:
            return "Not prime"
    return "Prime"

res=prime_check(2)
print(res)
'''
#8. Write a function to return the second-largest element in a list.
'''
def second_largest(n):
    largest=second=-1
    for i in n:
        if i>largest:
            second=largest
            largest=i
        elif i>second and i!=largest:
            second=i
    return second

n=[3,6,8,7,9]
res=second_largest(n)
print("Second largest =",res)
'''
#9. Write a function to count vowels in a string.
'''
def vowel_cnt(n):
    vowel_cnt=0
    for i in n:
        if i in "AEIOUaeiou":
            vowel_cnt+=1
    return vowel_cnt

res=vowel_cnt("Gowthamiiii")
print("Vowel count =",res)
'''
#10. Write a function to remove duplicates from a list while preserving order.
'''
def duplicate_remove(n):
    duplicate=[]
    for i in n:
        if i not in duplicate:
            duplicate.append(i)
    return duplicate

n=[1,2,3,2,4,2,5,4]
res=duplicate_remove(n)
print(res)
'''
#11. Write a recursive function to calculate factorial.
'''
def fact(n):
        if n<0:
            return "Factorial is not defined"
        if n==0 or n==1:
            return 1
        return n*fact(n-1)
res=fact(5)
print("Factorial =",res)
'''
#12. Write a recursive function to calculate the nth Fibonacci number.
'''
def fib(n):
    if n<0:
        raise ValueError("n must be a non-negative integer")
    if n<=1:
        return n
    return fib(n-1) + fib(n-2)
    
    
n=int(input("enter the number:"))
res=fib(n)
print("Nth fibonacci number =",res)
'''
#13. Write a function using *args to find the average of numbers.
'''
def avg_num(*n):
    return sum(n)/len(n)
res=avg_num(10,30,50)
print("average =",res)
'''
#14. Write a function using **kwargs to display employee details.
'''
def details(**n):
    return n
res=details(name='Gowthami',age=21,course='Python')
print(res)
'''
#15. Write a function that accepts a list and returns a dictionary containing even and odd numbers separately.
'''
def even_odd(n):
    result={"Even":[],"Odd":[]}
    for i in n:
        if i%2==0:
            result["Even"].append(i)
        else:
            result["Odd"].append(i)
    return result
n=[1,2,3,4,5,6,7]
res=even_odd(n)
print(res)
'''













