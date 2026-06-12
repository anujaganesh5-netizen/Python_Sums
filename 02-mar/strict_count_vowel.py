# # Strict Vowels Count
# Given a string count number of distinct vowels in the String. Consider all the inputs to be in lowercase
# Input: cool
# Output: 1
# Explanation: Since o is coming twice, but we need distinct counts so its only 1.


# def count_vowels(word):
#     vowels="aeiou"
#     count=0
#     for i in range(0,len(word),+1):
#         if word[i] in vowels :
#                 count+=1
#                 print(word[i] , count)
#                 break

# count_vowels("cool")

def count_vowels(word):
    vowels = "aeiou"
    count_vowels = set()
    for i in range(0, len(word), +1):
        if word[i] in vowels:
            count_vowels.add(word[i])               
    return len(count_vowels)
print(count_vowels("cool"))