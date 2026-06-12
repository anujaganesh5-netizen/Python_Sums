# Print numbers that appear more than once (duplicates only)
# Input: [1,4,2,7,4,1,8,2,2]
#  Output → 1, 2, 4


# def number_repeat(nums):
    # count=0
    # for i in range(0,len(num),+1):
    #     if num[i]==num:
    #         count+=1
    #         if count>1:
    #             print(num[i])
nums = [1, 4, 2, 7, 4, 1, 8, 2, 2]
seen = []
duplicates = []

for num in nums:
    if num in seen and num not in duplicates:
        duplicates.append(num)
    else:
        seen.append(num)

for d in sorted(duplicates):
    print(d, end=", ")

    

# number_repeat([1,4,2,7,4,1,8,2,2])