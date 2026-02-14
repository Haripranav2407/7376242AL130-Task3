lst=[1,2,2,2,3,1,1]
res=[lst[0]]
for i in range(len(lst)-1):
    if lst[i]!=lst[i-1]:
        res.append(lst[i])
print(res)        