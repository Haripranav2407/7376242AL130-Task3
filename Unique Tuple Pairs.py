pairs = [(1,2), (2,1), (3,4)]
unique = []
seen = set()
for a, b in pairs:
    normalized = tuple(sorted((a, b)))  # (2,1) → (1,2)
    if normalized not in seen:
        seen.add(normalized)
        unique.append((a, b))
print(unique)