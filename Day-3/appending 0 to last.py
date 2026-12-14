l=list(map(int,input().split()))
s=[]
o=[]
for i in l:
    if(i==0):
        s.append(i)
    else:
        o.append(i)
if(s):
    o.extend(s)
print(o)
