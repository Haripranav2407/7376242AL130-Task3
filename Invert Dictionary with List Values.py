students = {
    "Alice": "CSE",
    "Bob": "ECE",
    "Charlie": "CSE",
    "David": "EEE"
}
dept_students = {}
for student, dept in students.items():
    if dept not in dept_students:
        dept_students[dept] = []
    dept_students[dept].append(student)
print(dept_students)