#Create a string variale and perform: length, first 5 chars, last 5 chars, chars 2 to 5, chars from  5 to end, concatenate, replace, split, repeat n times
string1 = input("Enter Your string1: ")
print("Length of string1:", len(string1))
print("First 5 chars:", string1[:5])
print("Last 5 chars:", string1[-5:])
print("Chars 2 to 5:", string1[2:5])
print("Chars from 5 to end:", string1[5:])

string2 = input("Enter Another String: ")
print("Concatenated String:", string1 + string2)
print("Replaced String:", string1.replace("S", "A"))
print("Split String:", string1.split())
n = 3
print("Repeated String:", string1 * n)
