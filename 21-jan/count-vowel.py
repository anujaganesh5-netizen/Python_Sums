# Write a function that counts how many vowels are present in the string. 

def vowel_count(word):
    count=0
    x="aeiouAEIOU"
    for i in range(0,len(word),+1):
        if word[i] in x:
            count+=1
    print(count)

vowel_count("academy")
