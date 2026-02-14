matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 7]
]
is_unique = True
for row in matrix:
    if len(row) != len(set(row)):
        is_unique = False
        break
print(is_unique)