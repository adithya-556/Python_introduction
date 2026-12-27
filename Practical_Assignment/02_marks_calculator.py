# Student Marks Calculator

# Accept student details
name = input("Enter student name: ")
english = int(input("English marks: "))
mathematics = int(input("Mathematics marks: "))
physics = int(input("Physics marks: "))
chemistry = int(input("Chemistry marks: "))
computer_science = int(input("Computer Science marks: "))

# Constants
MAX_MARKS = 500
NUMBER_OF_SUBJECTS = 5

# Calculations
total_marks = (
    english + mathematics + physics
    + chemistry + computer_science
)

average = total_marks / NUMBER_OF_SUBJECTS
percentage = (total_marks / MAX_MARKS) * 100

# Display marks report
print("=" * 40)
print("STUDENT MARKS REPORT".center(40))
print("=" * 40)

print(f"Student Name     : {name}")
print(f"English          : {english}")
print(f"Mathematics      : {mathematics}")
print(f"Physics          : {physics}")
print(f"Chemistry        : {chemistry}")
print(f"Computer Science : {computer_science}")

print("-" * 40)

print(f"Total Marks      : {total_marks}/{MAX_MARKS}")
print(f"Average Marks    : {average:.2f}")
print(f"Percentage       : {percentage:.2f}%")

print("=" * 40)