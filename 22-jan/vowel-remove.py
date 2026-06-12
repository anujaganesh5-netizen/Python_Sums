# Write a function that takes a string and returns a **new string with all vowels removed**.
# new_string(“education”) -> “dctn”
# new_string(“academy”) -> “cdmy”

def vowel_remove(words):
    vowel="aeiouAEIOU"
    result=""
    for i in range(0,len(words),+1):
        if words[i] not in vowel:
            result+=words[i]
    return result

print(vowel_remove("education"))
print(vowel_remove("academy"))