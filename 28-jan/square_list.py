# - Square Each Number in a List
#   Write a Python program to create a new list that contains the squares of all numbers from a given list.

# ```python
# Input: [2, 3, 4, 5]
# Output: [4, 9, 16, 25]
# ```

def square_list(num):
    result=[]
    for i in range(0,len(num),+1):
        result.append(num[i] * num[i])
    print(result)

square_list([2,3,4,8,5])