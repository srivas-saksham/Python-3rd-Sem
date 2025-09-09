# Question 5: Check if all elements of a tuple are numbers

t = (1, 2, 3.5, 4, 5)

all_numbers = all(isinstance(x, (int, float)) for x in t)

print("All elements are numbers:", all_numbers)
