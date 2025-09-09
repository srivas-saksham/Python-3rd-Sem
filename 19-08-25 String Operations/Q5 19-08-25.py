#Take input in to integers variables & perform all the bitwise operators including shift operator
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 2)
print("Right Shift:", a >> 2)
