records = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"}
]
if not records:
    print("Consistent")
else:
    first_keys = set(records[0].keys())
    consistent = all(set(r.keys()) == first_keys for r in records)
    print("Consistent" if consistent else "Inconsistent")