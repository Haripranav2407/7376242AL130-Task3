lst=[[1,2,3],[4,5,6],[7,8,9]]
max_ele=0
for i in lst:
    max_ele=0
    for j in i:
        if j>max_ele:
            max_ele=j
    print(max_ele)       