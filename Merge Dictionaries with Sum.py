d1 = {'a': 2, 'b': 3}
d2 = {'a': 4, 'b': 1}
result = {}
for key in d1:
    result[key] = d1[key] + d2[key]
print(result)