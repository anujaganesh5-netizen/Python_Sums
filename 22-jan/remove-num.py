# Write a python script to drop all the numbers from the given string 
# Input -> “He12llo, Py00th55on”
# Output -> “Hello, Python”

def remove_num(words):
    num="0123456789"
    result=""
    for i in range(0,len(words),+1):
        if words[i] not in num:
            result+=words[i]
    print(result)
remove_num("He12llo, Py00th55on")