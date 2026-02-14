data = [
    {"dept": "CSE", "gender": "M"},
    {"dept": "ECE", "gender": "F"},
    {"dept": "CSE", "gender": "F"},
    {"dept": "EEE", "gender": "M"}
]
summary = {
    "rows": len(data),
    "unique_values": {}
}
if data:
    keys = data[0].keys()

    for key in keys:
        unique_vals = set(row[key] for row in data)
        summary["unique_values"][key] = len(unique_vals)
print(summary)