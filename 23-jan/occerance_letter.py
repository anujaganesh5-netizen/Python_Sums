# Write a python script to print the occurrences of a given letter in a word.
# Input -> word -> “Mississippi”, letter -> “s”
# Output -> 4

word = "Mississippi"
letter = "M"
count = 0
for ch in word:
    if ch == letter:
        count += 1

print(count)
