data = [("Alice", 85), ("Bob", 72), ("Charlie", 90)]
sorted_data = sorted(data, key=lambda x: x[1], reverse=True)
print(sorted_data)