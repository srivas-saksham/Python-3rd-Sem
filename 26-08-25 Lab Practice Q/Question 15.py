# Question 15: Remove a key from the dictionary safely without error. Also check if a key exists in a dictionary.

my_dict = {"a": 1, "b": 2, "c": 3}

# Check if key exists
print("b" in my_dict)

# Safely remove a key
removed_value = my_dict.pop("b", None)
print("Removed:", removed_value)
print("Updated dict:", my_dict)
