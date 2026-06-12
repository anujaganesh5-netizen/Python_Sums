# Count pairs where the second number is bigger
# Test case 1:
# Input

# [1, 5, 2, 6, 3, 9]
# Output

# 3
# Test case 2:
# Input

# [10, 9, 8, 7]
# Output

# 0

def even_count(num):
    count=0
    even=[]
    odd=[]
    for i in range(0,len(num),+1):
        if i%2==0:
            even.append(num[i])
        else:
            odd.append(num[i])
    for i in range(len(even)):
        if even[i]<odd[i]:

            count+=1
    print(count)            
        
even_count([1, 5, 2, 6, 3, 9])
even_count([10, 9, 8, 7])