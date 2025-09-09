#Create a tuple to store student details: name, age, subject, try to change the age of a student
student = ("Pineapple", 20, "Mathematics")

print("Student Details:")
print("Name:", student[0])
print("Age:", student[1])
print("Subject:", student[2])

# Attempting to change the age: ERROR
try:
    student[1] = 21
except TypeError:
    print("Error: Tuples are immutable and cannot be changed.")