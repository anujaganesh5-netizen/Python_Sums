# Write a function to check whether a word is the same when read backward.
#   (Bonus: Don’t use slicing or built-ins — use loops only.)
# Print "Yes", if found matching,Print "No", if not matching
# Input: word = "level" Output: Yes
# Input: word = "section", Output: No

def check_backward(word):
    length = len(word)

    for i in range(length // 2):
        if word[i] != word[length - i - 1]:
            print("No")
            return
    print("Yes")


check_backward("level")    
check_backward("section")
