# Question 1: Combine two lists into one and remove duplicates

# Sample Input
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

combined_list = list1 + list2
print("Combined List:", combined_list)

unique_list = list(set(combined_list))
print("Unique List (duplicates removed):", unique_list)

unique_list.sort()
print("Sorted Unique List:", unique_list)
