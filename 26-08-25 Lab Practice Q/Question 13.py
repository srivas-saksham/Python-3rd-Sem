# Question 13: Count occurrences of each character in a string

text = "programming"

count = {}
for char in text:
    count[char] = count.get(char, 0) + 1

print(count)
