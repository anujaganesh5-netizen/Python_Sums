# Write a function that takes a sentence and counts how many “words” it has (words are separated by spaces).  
# count_words("Python is fun")  -> 3
# count_words("I love programming in Java") -> 5

def count_words(words):
    count=1
    result=""
    for i in range(0,len(words),+1):
        if words[i] == " ":
            count+=1
#             result+=count
#         else:
#             count+=words[i]
#             result=" "

    print(count)
count_words("Python is fun") 
count_words("I love programming in Java") 