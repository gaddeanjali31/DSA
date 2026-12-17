s=input()
t=[]
for i in s:
    if len(t)==0:
        t.append(i)
    else:
        if t[-1]!=i:
            t.append(i)
        else:
            t.pop()
t1=""
for i in t:
    t1+=i
print(t1)
