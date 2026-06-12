# Write a function that replaces every vowel in a string with the symbol `-`.
# replace_vowels(“banana”) -> b-n-n-
# replace_vowels(“arrow”) -> “-rr-w”

def replace_vowels(word):
    vowel ="aeioAEIOU"
    result=""
    for i in range(0,len(word),+1):
        if word[i] in vowel:
            result+="-"
        else:
            result+=word[i]
    return result
print(replace_vowels("orange"))
print(replace_vowels("banana"))
print(replace_vowels("arrow"))