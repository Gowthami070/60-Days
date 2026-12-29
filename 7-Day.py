#1. Write a function to calculate the square of every number in a list using map().
'''
numbers=[1,2,3,4,5]
res=list(map(lambda x:x**2,numbers))
print(res)
'''
#2. Use filter() to extract all even numbers from a list.
'''
nums=[1,2,3,4,5,6]
res=list(filter(lambda x: x%2==0,nums))
print(res)
'''
#3. Use reduce() to calculate the product of all list elements.
'''
from functools import reduce
nums=[1,2,3,4,5]
res=reduce(lambda a,b:a*b,nums)
print(res)
'''
#4. Write a recursive function to calculate the sum of numbers from 1 to N.
'''
def sum_nums(n):
        if n<0:
            return 0
        if n==1:
            return 1
        return n+sum_nums(n-1)
res=sum_nums(5)
print("sum =",res)
'''
#5. Write a recursive function to reverse a string.
'''
def str_rev(s):
    if len(s) <= 1:
        return s
    return str_rev(s[1:]) + s[0]
print(str_rev("Python"))
'''
#6. Write a function that accepts another function as an argument.
'''
def square(num):
    return num*num
def double(num):
    return num*2
def apply_operation(func,value):
    return func(value)
print(apply_operation(square,5))
print(apply_operation(double,5))
'''
#7. Create a closure that remembers a student's name and prints it.
'''
def outer(msg):
    def inner():
        print(msg)
    return inner
res=outer("Hello")
res()
'''
#8. Write a recursive function to calculate Fibonacci numbers.

def fibonacci(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)
print(fibonacci(6))

#9. Use map() to convert a list of strings into uppercase.
#10. Use filter() to extract prime numbers from a list.
#11. Create a decorator that prints the execution time of a function.
#12. Create a decorator that checks whether a user is authenticated before executing a function.
#13. Create a decorator that counts how many times a function is called.
#14. Write a recursive function to find the sum of digits of a number.
#15. Write a function that accepts *args and returns the second-largest distinct number.

























