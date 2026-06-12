#  Count Elements Greater Than 50
#   Given a list of numbers, count how many numbers are greater than 50.


# ```python
# Input: [20, 60, 75, 45, 90, 35]
# Output: 3
# # 60, 75, 90

def count_greater(num):
    count=0
    for i in range(0,len(num),+1):
        if num[i] > 50:
            count+=1
    print(count)

count_greater([20, 60, 75, 45, 90, 35])
count_greater([200, 60, 75, 45, 90, 35])