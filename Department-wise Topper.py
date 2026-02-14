students = [
    {"name": "Alice", "dept": "CSE", "marks": 85},
    {"name": "Bob", "dept": "ECE", "marks": 78},
    {"name": "Charlie", "dept": "CSE", "marks": 92},
    {"name": "David", "dept": "ECE", "marks": 88},
    {"name": "Eva", "dept": "EEE", "marks": 90}
]
topper_by_dept = {}
for s in students:
    dept = s["dept"]
    if dept not in topper_by_dept or s["marks"] > topper_by_dept[dept]["marks"]:
        topper_by_dept[dept] = s

result = {dept: info["name"] for dept, info in topper_by_dept.items()}

print(result)