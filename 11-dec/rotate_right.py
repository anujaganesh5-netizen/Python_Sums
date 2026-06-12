# Rotate a list to the right by 1 step (no slicing)
# Input: [1,2,3,4,5]
#  Output: [5,1,2,3,4]

def rotate_right(num):
    new=[]
    for i in range(-1,len(num)-1):
        new.append(num[i])
    print(new)

rotate_right([1,2,3,4,5])