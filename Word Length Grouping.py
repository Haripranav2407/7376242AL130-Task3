words = ["cat", "apple", "dog", "banana", "bat"]
grouped = {}
for w in words:
    l = len(w)
    if l not in grouped:
        grouped[l] = []
    grouped[l].append(w)
print(grouped)