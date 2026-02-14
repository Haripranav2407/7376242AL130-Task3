data = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 88
}
max_key = max(data, key=data.get)
print(max_key)