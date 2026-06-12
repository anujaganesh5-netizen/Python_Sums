# Write a python script to reverse the words in a given sentence.
# Input -> “Abc def”
# Output -> “cbA fed”

# sentence = "Abc def"
# words = sentence.split()

# for word in words:
#     reversed_word = ""
#     for i in range(len(word) - 1, -1, -1):
#         reversed_word += word[i]
#     print(reversed_word, end=" ")

def reverse_word(word):
    reverse=word.split()
    result=""
    for ch in reverse:
        output=""
        for i in range(len(word)-1,-1,-1):
            output+=word[i]
    print(output)
reverse_word("Abc def")

