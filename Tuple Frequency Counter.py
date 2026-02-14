tuples_list = [(1, 2), (3, 4), (1, 2), (5, 6), (3, 4), (1, 2)]
count_dict = {}
for t in tuples_list:
    if t in count_dict:
        count_dict[t] += 1
    else:
        count_dict[t] = 1
print(count_dict)