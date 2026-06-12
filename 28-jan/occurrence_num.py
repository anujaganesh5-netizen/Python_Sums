# Count Occurrences of a Given Number
#   Write a program to count how many times a specific number appears in a list.


# ```python
# Input: numbers = [3, 5, 3, 8, 3, 9], target = 3
# Output: 3



def occurrence_num(num, targets):
    count=0
    for i in range(0,len(num),+1):
        if num[i] == targets:
            count+=1
    print(count)

occurrence_num([3, 5, 3, 8, 3, 9],3)