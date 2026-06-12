# ### STRINGS
# - Write a program that takes a string as input and counts the number of uppercase letters in it.
# ```python
# # test case 1
# Input: "HelloWorld"
# Output: 2
# # explanation -> H , W are upper case so, output is 2


def count_uppercase(word):
    count=0
    upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for ch in word:
        if ch in upper:
            count+=1
    print(count)
count_uppercase("HelloWorld")
count_uppercase("ABCDEFGHIJKLMNOPQRSTUVWXYZ")