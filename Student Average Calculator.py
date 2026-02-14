students = {
    "Alice": [80, 75, 90],
    "Bob": [60, 70, 65],
    "Charlie": [85, 88, 92]
}
averages = {}
for name, marks in students.items():
    avg = sum(marks) / len(marks)
    averages[name] = avg
print(averages)