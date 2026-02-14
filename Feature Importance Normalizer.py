features = {
    "speed": 4,
    "accuracy": 2,
    "memory": 4
}
total = sum(features.values())
normalized = {k: v / total for k, v in features.items()}
print(normalized)