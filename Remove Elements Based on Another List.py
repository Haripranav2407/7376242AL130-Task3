data = [1, 2, 3, 4, 5, 6]
remove_list = [2, 4, 6]
remove_set = set(remove_list)
result = [x for x in data if x not in remove_set]
print(result)