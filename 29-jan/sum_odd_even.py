# # sum_odd_even - 
# Find Sum of Odd and Even Numbers Separately
#   Write a program that finds the sum of all odd numbers and even numbers in a list separately.


# ```python
# Input: [10, 15, 20, 25, 30]
# Output: even_sum = 60, odd_sum = 40
# ``` 


def sum_odd_even(num):
    sum_even=0
    sum_odd=0
    for ch in num:
        if ch % 2==0:
            sum_even+=ch
        else:
            sum_odd+=ch
    print("even_sum" , sum_even)
    print("odd_sum" , sum_odd)

sum_odd_even([10, 15, 20, 25, 30])
