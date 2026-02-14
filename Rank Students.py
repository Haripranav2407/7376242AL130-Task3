name=["A","B","C","D"]
mark=[10,20,30,40,50]
stud=list(zip(name,mark))
stud.sort(key=lambda x:x[1],reverse=True)
rank=1
prev_mark=None
for i,(name,mark) in enumerate(stud):
    if mark!=prev_mark:
        rank=i+1
    print(name,mark)
    prev_mark=mark    