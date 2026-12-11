# get name
name = input("Enter student name: ")

grades = []

#gather 5 grades
for i in range(5):
    grade = float(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

# calc the values
average = sum(grades) / len(grades)
highest = max(grades)
lowest = min(grades)

# determine average
if average >= 90:
    letterGrade = "A"
elif average >= 80:
    letterGrade = "B"
elif average >= 70:
    letterGrade = "C"
elif average >= 60:
    letterGrade = "D"
else:
    letterGrade = "F"

# display
print("\n--- Student Grade Report ---")
print(f"Student: {name}")
print(f"Average: {average:.2f}%")
print(f"Highest Grade: {highest:.2f}%")
print(f"Lowest Grade: {lowest:.2f}%")
print(f"Letter Grade: {letterGrade}")

if average >= 60:
    print("Status: Passing")
else:
    print("Status: Failing")