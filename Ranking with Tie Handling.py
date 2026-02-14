data = [
    ("Alice", 100),
    ("Bob", 90),
    ("Charlie", 90),
    ("David", 80)
]

# sort by score descending
data.sort(key=lambda x: x[1], reverse=True)

result = []
rank = 0
prev_score = None
for i, (name, score) in enumerate(data):
    if score != prev_score:
        rank = i + 1
    result.append((name, score, rank))
    prev_score = score
print(result)