# Question 19: Find the First Non-Repeating Element in a List

arr = [1, 2, 2, 3, 4, 4, 5]

for num in arr:
    if arr.count(num) == 1:
        print(num)   # 1
        break
