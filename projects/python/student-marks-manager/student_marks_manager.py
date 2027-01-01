# Student Marks Manager

name = input("Enter student name: ")

mark1 = int(input("Enter subject 1 marks: "))
mark2 = int(input("Enter subject 2 marks: "))
mark3 = int(input("Enter subject 3 marks: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\n----- Student Result -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 35:
    print("Grade: D")
else:
    print("Grade: Fail")