# Question 18: Find Common Elements in Multiple Lists

l1 = [1, 2, 3, 4]
l2 = [2, 4, 6, 8]
l3 = [4, 8, 12, 2]

common = list(set(l1) & set(l2) & set(l3))
print(common)   # [2, 4]
