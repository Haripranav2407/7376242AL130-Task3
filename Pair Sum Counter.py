lst=[1,2,3,4,5,6,7,8,9,10]
k=5
c=0
seen=set()
for i in lst:
    if k-i in seen:
        c+=1
    seen.add(i)    
print(c)            