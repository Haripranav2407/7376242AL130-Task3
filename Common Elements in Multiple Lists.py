list1 = [1, 2, 3, 4]
list2 = [2, 3, 5, 6]
list3 = [0, 2, 3, 7]
common = list(set(list1) & set(list2) & set(list3))
print(common)