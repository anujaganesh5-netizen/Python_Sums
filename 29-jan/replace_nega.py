# Replace Negative Numbers with 0
#   Write a program that replaces all negative numbers in a list with 0.


# ```python
# Input: [5, -3, 9, -8, 2]
# Output: [5, 0, 9, 0, 2]
# ```

def replace_nega(num):
    result=[]
    for i in range(0,len(num),+1):
        if num[i] < 0:
             num[i]=0
             result.append(num[i])
        else:
            result.append(num[i])
    print(result)

replace_nega([5, -3, 9, -8, 2])