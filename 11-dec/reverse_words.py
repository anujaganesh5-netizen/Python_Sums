# # Reverse only the words, not the whole sentence
# # Input: "I love python"
# #  Output → "I evol nohtyp"


word="I love python""I love python"
res=[]
new="" 
for i in range(len(word)):
    if word[i]!=" ":
        new+=word[i]
    else:
        res.append(new)
        new=" "
res.append(new)
result=""
new_1=""
for el in res:
    for i in range(len(el)):
        result=el[i]+result
    new_1=new_1+result+" "
    result=""
print(new_1)




# def remove_spaces(sentence):
#     #start
#     result = []
#     word = ""
#     # loop
#     for i in range(0,len(sentence),+1):
#         # single whitespace
#         if sentence[i] != " ":
#             word = word + sentence[i]
#         else:
#              # push word into result
#             if word not in result:
#                 result.append(word)
#             word = ""
#     result.append(word)
#     print(result)
#     final = ""
#     for word in result :
#         final = final + word + " "
#     print(final)
#     #stop
# remove_spaces("secret  mission  starts   here")



# input="Hello World"
# Output="olleH dlroW"

def reverse_word(x):
    for i in x:
        x.split()
print(i)