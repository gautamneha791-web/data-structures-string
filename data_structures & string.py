# step 1: create a dictionary of students and their marks
students = {
    "Neha": 85,
    "Rahul": 90,
    "Aman": 78,
    "priya": 92,
}

# step 2: ask the user to input a student's name
name = input("Enter the student name:'s name: ")

# step 3 & 4: retrieve and display marks or show message if not found
if name in students:
    print(f"{name}'s marks are: {students[name]}")
else:
    print("Student not found in the dictionary.")

