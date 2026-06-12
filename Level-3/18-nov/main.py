# smallest word in a sentence;
def smallest_word(a):
    words= a.split()
    sentence=words[0]
    for el in words:
         if len(el)< len(sentence):
            sentence=el
            return sentence
print(smallest_word("Python is super powerful"))


#  increasing if every next element is greater than the previous one(Boolean)
def increasing_nxt_element(x):
    result= True 
    for i in range(1, len(x)):
        if x[i] <= x[i-1]:
            result= False
            break
    print(result)
increasing_nxt_element([1, 3, 5, 9])
increasing_nxt_element([2,2,5] )
increasing_nxt_element([10,5,6] )

# Reverse characters only at even index positions Indices
def even_index(x):
    result=""
    for i in range(0,len(x),+1):
        if i %2==0:
            result += x[i]
    print(result[::-1])
even_index("abcdefg")

# Replace characters at odd indexes with *
def replace_odd_index(x):
    result = ""
    for i in range(len(x)):
        if i % 2 != 0:
            result += "*"
        else:
            result += x[i]
    return result

print(replace_odd_index("hello"))
