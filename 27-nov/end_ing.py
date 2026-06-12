# Words Ending in "ing"
# Input:
# ["playing", "run", "walking", "see", "coding"]
# Expected Output:
# ["playing", "walking", "coding"]    
# print("Hello World")                    
def end_ing(words):
    result=[]
    letter="ing"
    for i in range(len(words)):
        if words[i][-3:-1]in letter:    
            result.append(words[i])
    print(result)   
end_ing(["playing", "run", "walking", "see", "coding"])     


# Method 1 -> ([-3])
# Method 2 ->  [-3:-1]       