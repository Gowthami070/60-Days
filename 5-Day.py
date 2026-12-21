                                   #LIST
#1. Find the sum of all elements in a list without using sum().
'''
total_sum=0
num=[1,2,3,4,5]
for i in num:
    total_sum+=i
print("sum =",total_sum)
'''
#2. Find the largest and smallest elements without using max() and min().
'''
num=[1,2,3,4,5]
largest=smallest=num[0]
for i in num:
    if i>largest: 
        largest=i
    elif i<smallest and i!=largest:
        smallest=i
print("Largest =",largest)
print("Smallest =",smallest)
'''
#3. Count even and odd numbers in a list.
'''
num=[1,2,3,4,5]
even_cnt=odd_cnt=0
for i in num:
    if i%2==0:
        even_cnt+=1
    else:
        odd_cnt+=1
print("Even cnt=",even_cnt)
print("Odd cnt=",odd_cnt)
'''
#4. Reverse a list without using reverse() or slicing.
'''
num=[1,2,3,4,5]
reversed_list=[]
for i in range(len(num) -1,-1,-1):
    reversed_list.append(num[i])
print(reversed_list)
'''
#5. Remove duplicate elements from a list.
'''
num=[1,2,1,3,4,3]
unique_list=[]
for i in num:
    if i not in unique_list:
        unique_list.append(i)
print(unique_list)
'''
#6. Find the second-largest distinct element in a list.
'''
num=[1,2,3,4,5]
largest=second=num[0]
for i in num:
    if i>largest:
        second=largest
        largest=i
    elif i>second and i!=largest:
        second=i
print("Second largest =",second)
'''
#7. Find the frequency of every element in a list.
'''
num=[1,2,1,3,4,3]
frequency=[]
for i in num:
    if i not in frequency:
        cnt=num.count(i)
        frequency.append([i,cnt])
    else:
        cnt=cnt+1
print(frequency)
'''
#8. Separate even and odd numbers into two different lists.
'''
num=[1,2,3,4,5]
even_list=[]
odd_list=[]
for i in num:
    if i%2==0:
        even_list.append(i)
    else:
        odd_list.append(i)
print("Even :",even_list)
print("Odd :",odd_list)
'''
#9. Merge two lists and sort the result without using sort().
'''
l1=[1,3,5]
l2=[2,4,6]
merged_list=l1+l2
print(sorted(merged_list))
'''
#10. Find common elements between two lists.
'''
n1=[1,2,3,4,5]
n2=[1,4,3]
common_elements=[]
for i in n1:
    for j in n2:
        if i==j:
            common_elements.append(i)
print(common_elements)
'''
#11. Move all zeros to the end of a list.
'''
num=[1,0,2,0,3]
for i in num:
    if i==0:
        num.remove(i)
        num.append(i)
print(num)
'''
#12. Rotate a list to the right by K positions.
'''
x=[1,2,3,4,5]
k=2
if x:
    k=k%len(x)
    x=x[-k:]+x[:-k]
print(x)
'''
#13. Find the missing number from a list containing numbers from 1 to N.
'''
nums = [1, 2, 3, 5, 6]
n=len(nums)+1
expected_sum=n*(n+1)//2
actual_sum=sum(nums)
num=expected_sum-actual_sum
print("Missing num =",num)
'''
#14. Find pairs whose sum equals a target.
'''
nums = [3, 6, 2, 7, 11, 15]
target = 9
seen=set()
pairs=[]
for num in nums:
    complement=target-num
    if complement in seen:
        pairs.append((complement, num))
    seen.add(num)
print(pairs)
'''
#15. Find the maximum sum of a contiguous subarray (Kadane's Algorithm).
    
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
current_sum=nums[0]
max_sum=nums[0]
for num in nums:
    current_sum=max(num,current_sum+num)
    max_sum=max(max_sum,current_sum)
print(max_sum)































