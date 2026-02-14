lst=list(map(int,input().split()))
tup=()
min_ele=lst[0]
max_ele=lst[0]
sum=0
for i in lst:
    if i>max_ele:
        max_ele=i
    elif i<min_ele:
        min_ele=i    
    sum+=i 
avg=sum/len(lst)
tup=(min_ele,max_ele,avg)
print(tup)