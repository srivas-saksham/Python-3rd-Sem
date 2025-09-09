# Create a list of 5 numbers. Try to: add new number to list, replace the no, print selected element from the list.
numbers = []
for i in range(5):
    num = int(input("Enter Number " + str(i + 1) + ": "))
    numbers.append(num)

num_append = int(input("Enter a number to append to the list: "))
numbers.append(num_append)

num_replace = int(input("Enter a number to replace the second element: "))
numbers[1] = num_replace

print("Selected element:", numbers[2])