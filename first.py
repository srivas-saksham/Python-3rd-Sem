print("Welcome, World!");

# Addtion of two numbers
print("--------- Addition Example ---------");
a = input("Enter Number A: ");
b = input("Enter Number B: ");
print("Sum of A and B is: ", int(a) + int(b));

print("Type of A is: ", type(a));
print("Type of B is: ", type(b));

# One string one number and how msg hello aman you are 20 yrs old.
print("--------- String and Number Example ---------");
a = "Aman";
b = 20;
print("Hello", a, "you are", b, "yrs old.");

# One string one number and how msg hello aman you are 20 yrs old. (User Input)
print("--------- User Input Example ---------");
a = input("Enter your name: ");
b = input("Enter your age: ");
print("Hello", a, "you are", b, "yrs old.");

# One string one number and how msg hello aman you are 20 yrs old. (Escape Sequence)
print("/n--------- Escape Sequence Example ---------");
a = input("Enter your name: ");
b = input("Enter your age: ");
print("Hello", a, "you are\n\t", b, "yrs old.");

# Swap two numbers without using hte two numbers
print("/n--------- Escape Sequence Example ---------");
a = 10
b = 20
a, b = b, a  # Swapping values
print("Value of A is: ", a);
print("Value of B is: ", b);

# contatation o a string and an integer
print("--------- Concatenation Example ---------");
a = input("This is String: ");
b = int(input("Enter your age: "));
print(a + str(b));

# bitwise operators
print("--------- Bitwise Operators Example ---------");
a = 10  # 1010 in binary
b = 4   # 0100 in binary
print("A & B =", a & b);
print("A | B =", a | b);
print("A ^ B =", a ^ b);
print("~A =", ~a);      
print("A << 1 =", a << 1);
print("A >> 1 =", a >> 1);