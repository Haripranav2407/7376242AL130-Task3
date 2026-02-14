records = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"},
    {"id": 1, "name": "A"},
    {"id": 3, "name": "C"},
    {"name": "B", "id": 2}
]
seen = set()
duplicates = []
for record in records:
    record_tuple = tuple(sorted(record.items()))
    if record_tuple in seen:
        duplicates.append(record)
    else:
        seen.add(record_tuple)
print("Duplicate records:", duplicates)