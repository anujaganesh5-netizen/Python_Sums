# - Sum of First and Last Elements


# Write a program to find the sum of the first and last elements of a list.


# ```python
# Input: [10, 20, 30, 40, 50]
# Output: 60  # (10 + 50)
# ```

def sum_first_last(nums):
    first = nums[0]
    last = nums[-1]
    for nums in nums:
        last = nums
    print(first + last)

sum_first_last([10, 20, 30, 40, 50])

