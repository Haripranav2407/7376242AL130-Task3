lst=[1,2,2,3,4,4,5]
# new_list=set(lst)
# new_list=list(new_list)
# print(new_list)
new_list=[]
for i in lst:
    if lst.count(i)==1:
        new_list.append(i)
print(new_list)                 