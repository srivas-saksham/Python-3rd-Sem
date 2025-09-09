# Question 2: Find the second largest number in a list of integers

numbers = [10, 20, 4, 45, 99, 99]

unique_numbers = list(set(numbers))
unique_numbers.sort()

if len(unique_numbers) >= 2:
    print("Second Largest:", unique_numbers[-2])
else:
    print("List does not have enough unique elements")
