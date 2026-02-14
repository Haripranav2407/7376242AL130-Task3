lst=[1,2,4,7,6,5]
lis=[]
max_ele=lst[-1]

for i in range(len(lst)-1,-1,-1):
    if lst[i]>=max_ele:
        max_ele=lst[i]
        lis.append(max_ele)
print(lis)        


