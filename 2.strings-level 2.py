#Level 2 – Intermediate String Programs
'''
Concepts: String methods, loops, conditions, counting and searching.
1. Write a program to count the number of vowels in a string.
2. Write a program to count the number of consonants in a string.
3. Write a program to count vowels and consonants separately.
4. Write a program to count uppercase and lowercase letters.
5. Write a program to count digits in a string.
6. Write a program to count special characters in a string.
7. Write a program to count spaces in a string.
8. Write a program to remove all spaces from a string.
9. Write a program to replace spaces with underscores.
10. Write a program to remove vowels from a string.
11. Write a program to find the frequency of a particular character.
12. Write a program to find the frequency of every character.
13. Write a program to check whether a string starts with a particular character.
14. Write a program to check whether a string ends with a particular character.
15. Write a program to remove duplicate characters from a string.
16. Write a program to find the first occurrence of a character.
17. Write a program to find the last occurrence of a character.
18. Write a program to count the number of words in a string.
19. Write a program to capitalize the first letter of every word.
20. Write a program to swap uppercase letters into lowercase and vice versa.
'''
#1.
'''
s='Gowthami'
vowel_cnt=0
for i in s:
    if i in 'aeiouAEIOU':
        vowel_cnt+=1
print("Vowels =",vowel_cnt)
'''
#2.
'''
s='Gowthami'
cons_cnt=0
for i in s:
    if i not in 'aeiouAEIOU':
        cons_cnt+=1
print("Consonent =",cons_cnt)
'''
#3.
'''
s='Gowthami'
vowel_cnt=0
cons_cnt=0
for i in s:
    if i in 'aeiouAEIOU':
        vowel_cnt+=1
    else:
        cons_cnt+=1
print("Vowels=",vowel_cnt)
print("Cons=",cons_cnt)
'''
#4.
'''
s='GowThaMi'
upper_cnt=0
lower_cnt=0
for i in s:
    if i.isupper():
        upper_cnt+=1
    else:
        lower_cnt+=1
print("Upper=",upper_cnt)
print("Lower=",lower_cnt)
'''
#5.
'''
s='hgr993843jksdjf'
digit_cnt=0
for i in s:
    if i.isdigit():
        digit_cnt+=1
print("Digit=",digit_cnt)
'''
#6.
'''
s='gow!@$th^*'
spl_cnt=0
for i in s:
    if i.isalpha():
        pass
    else:
        spl_cnt+=1
print("special=",spl_cnt)
'''
#7.
'''
s='python is very easy to learn and understand'
y=' '
space_cnt=0
for i in s:
    if i in y:
        space_cnt+=1
print("spaces=",space_cnt)
'''
#8
'''
s='python is very easy to learn and understand'
print(s.replace(" ",''))
'''
#9.
'''
s='python is very easy to learn and understand'
print(s.replace(" ",'_'))
'''
#10.
'''
def remove_vowels(s: str) -> str:
    vowels = set("aeiouAEIOU")
    return "".join(ch for ch in s if ch not in vowels)


# Example
print(remove_vowels("what is your name ?"))  # "wht s yr nm ?"
'''
#12

#s='Gowthami'
#print(s.startswith("G"))
#13 print(s.endswith('i'))


#14.
'''
s='programming'
print(set(s))
'''
'''y=[]
for i in s:
    if i not in y:
        y.append(i)
    else:
        y=i

print(y)
'''
#15.
'''
s='python is very easy to learn and understand'
#print(s.title())
word_cnt=0
for i in range(s):
    word_cnt+=1
print(word_cnt)
'''
#
'''
s="PYthOn prhfBHDFB"
print(s.swapcase())
'''





















































