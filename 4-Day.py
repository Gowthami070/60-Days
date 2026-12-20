                                    #Strings




#1. Find the length of a string without using len().
'''
n="Gowthami"
count=0
for i in n:
    count+=1
print("Length =",count)
'''
#2. Convert a string into uppercase and lowercase.
'''
n="Gowthami"
print("Upper case : ", n.upper())
print("Lower case : ", n.lower())
'''
#3. Reverse a string without using slicing.
'''
n="Python"
rev=""
for i in n:
    rev=i+rev
print(rev)
'''
#4. Count vowels and consonants in a string.
'''
n="Pyhton"
vowel_cnt=0
cons_cnt=0
for i in n:
    if i in "aeiouAEIOU":
        vowel_cnt+=1
    else:
        cons_cnt+=1
print("Vowels =",vowel_cnt)
print("consonents =",cons_cnt)
'''
#5. Count the number of spaces in a string.
'''
n="Hello we are learning python"
space=" "
space_cnt=0
for i in n:
    if i in space:
        space_cnt+=1
print("Spaces =",space_cnt)
'''
#6. Remove all spaces from a string.
'''
n="Hello we are learning python"
x=n.replace(" ","")
print(x)
'''
#7. Replace spaces with underscores.
'''
n="Hello we are learning python"
x=n.replace(" ",'_')
print(x)
'''
#8. Remove vowels from a string.
'''
n="Hello we are learning python"
vowels=set("AEIOUaeiou")
result = "".join(char for char in n if char not in vowels)
print(result)
'''
#9. Find the frequency of a particular character.
'''
char=input("Enter the char:")
n="kmasnduhf xmzmlxsoidjaisdhiasd"
print(n.count(char))
'''
#10. Find the frequency of every character.
'''
n="kmasnduhf xmzmlxsoidjaisdhiasd"
frequency=[]
for i in n:
    if i not in frequency:
        frequency.append(n.count(i))
print(frequency)
         '''
#11. Check whether a string starts with a particular character.
'''
n="gowthami"
print(n.startswith('g'))
'''
#12. Check whether a string ends with a particular character.
'''
n="gowthami"
print(n.endswith('i'))
'''
#13. Check whether two strings are anagrams.
'''
n1='listen'
n2='silent'
if sorted(n1)==sorted(n2):
    print("Anagram")
else:
    print("Not a anagram")
'''
#14. Find the first non-repeating character.
'''
n='swiss'
frequency=[]
for i in n:
    if n.count(i)==1:
        frequency.append(i)
        break
print(frequency)
'''
#15. Find the longest word in a sentence.





    
    





















