l=list(map(int,input().split()))
d={}
d=d.fromkeys(l,0)
for i in d.keys():
    d[i]=l.count(i)

a=[]
b=[]
for i in range(len(l)-1,-1,-1):
    while len(a)!=0 and d[l[i]]>=d[a[-1]]:
        a.pop()
    if len(a)==0:
        a.append(l[i])
        b.append(-1)
    elif d[a[-1]]>d[l[i]]:
        b.append(a[-1])
        a.append(l[i])
        
print(b[::-1])
            
            
    
