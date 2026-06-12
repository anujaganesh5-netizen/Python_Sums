# Write a function that prints the first and last characters of a given string

def first_last(words):
    for i in range(0,len(words),+1):
        return words[0],words[-1]
print(first_last("arraying"))