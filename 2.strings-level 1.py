#Level 1 – Basic String Programs
'''
Concepts: String input, indexing, slicing, basic operations.
1. Write a program to find the length of a string without using len().
2. Write a program to print each character of a string.
3. Write a program to find the first character of a string.
4. Write a program to find the last character of a string.
5. Write a program to reverse a string.
6. Write a program to convert a string into uppercase.
7. Write a program to convert a string into lowercase.
8. Write a program to convert the first character into uppercase.
9. Write a program to count the number of characters in a string.
10. Write a program to concatenate two strings.
11. Write a program to check whether a string is empty.
12. Write a program to access a character at a given index.
13. Write a program to extract the first three characters.
14. Write a program to extract the last three characters.
15. Write a program to check whether a given substring exists in a string.
'''
#-------------------------------------------------------------------------------

#1.
'''
s='Gowthami'
cnt=0
for i in s:
    cnt+=1
print("Length=",cnt)
'''
#2.
'''
s='Gowthami'
for i in s:
    print(i)
'''
#3.
'''
s='Gowthami'
print(s[0])
'''
#4.
'''
s='Gowthami'
print(s[-1])
'''
#5.
'''
s='Gowthami'
print(s[::-1])
'''
#6.
'''
s='Gowthami'
print(s.upper())
'''
#7.

s='Gowthami'
#8 print(s.lower())
#9
'''
cnt=0
for i in s:
    cnt+=1
print("Count=",cnt)
'''
#10
'''
n='Mareedu'
print(s+n)
'''
#11
'''
y=''
if s is y:
    print("Empty")
else:
    print("Not empty")
    '''
#12 print(s[:3])
#13 print(s[::-3])
'''
y='tha'
if y in s:
    print(True)
else:
    print(False)
'''
























