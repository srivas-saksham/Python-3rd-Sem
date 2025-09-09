# Question 16: Convert nested list into a flat list

nested = [[1, 2], [3, 4, [5, 6]], 7]

def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

print(flatten(nested))   # [1, 2, 3, 4, 5, 6, 7]
