#Level 3 – Advanced String Programs
'''
Concepts: String manipulation, logic building, slicing, loops and nested conditions.
1. Write a program to check whether a string is a palindrome.
2. Write a program to check whether two strings are anagrams.
3. Write a program to find duplicate characters in a string.
4. Write a program to find non-repeating characters in a string.
5. Write a program to find the first non-repeating character.
6. Write a program to find the most repeated character.
7. Write a program to find the least repeated character.
8. Write a program to reverse each word in a sentence.
9. Write a program to reverse the order of words in a sentence.
10. Write a program to find the longest word in a sentence.
11. Write a program to find the shortest word in a sentence.
12. Write a program to remove duplicate words from a sentence.
13. Write a program to find the common characters between two strings.
14. Write a program to check whether one string is a rotation of another.
15. Write a program to find the longest common prefix among multiple strings.
16. Write a program to find the longest substring without repeating characters.
17. Write a program to count the occurrences of each word in a sentence.
18. Write a program to find the second most repeated character.
19. Write a program to check whether a string contains only alphabets.
20. Write a program to check whether a string contains only digits without using isdigit().
'''

#--------------------------------------------------------------------------------

s='madam'
temp=s
pal=0
for i in s:
    char=s%10
    pal=pal*10+char
    s=s//10
if temp==pal:
    print("Palindrome")
else:
    print("Not a palidrome")
