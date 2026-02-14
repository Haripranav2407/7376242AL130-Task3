students = [
    {"name": "Alice", "marks": 85, "attendance": 90},
    {"name": "Bob", "marks": 78, "attendance": 95},
    {"name": "Charlie", "marks": 92, "attendance": 85}
]
performance = {}
for s in students:
    index = s["marks"] * 0.7 + s["attendance"] * 0.3
    performance[s["name"]] = index
topper = max(performance, key=performance.get)
print("Performance Index:", performance)
print("Topper:", topper)