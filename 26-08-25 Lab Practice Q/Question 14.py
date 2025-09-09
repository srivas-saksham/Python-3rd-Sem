# Question 14: Merge two dictionaries into one

d1 = {'A': 1, 'B': 2}
d2 = {'C': 3, 'D': 4}

merged = {**d1, **d2}
print(d1 | d2)
print(merged)
