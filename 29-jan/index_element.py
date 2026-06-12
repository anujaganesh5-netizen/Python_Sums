# - Write a program to print each element along with its index position.


# ```python
# Input: ["apple","banana","grapes"]
# Output:
# Index 0 apple
# Index 1 banana
# Index 2 grapes
# ```

def index_element(word):
    for i in range(0,len(word),+1):
        print("Index",i ,word[i])

index_element(["apple","banana","grapes"])