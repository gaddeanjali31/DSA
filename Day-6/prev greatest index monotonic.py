l=list(map(int,input().split()))
a=[]
b=[]
for i in range(0,len(l)):
    while len(a)!=0 and l[i]>=l[a[-1]]:
        a.pop()
    if len(a)==0:
        a.append(i)
        b.append(i-(-1))
    elif l[a[-1]]>l[i]:
        b.append(i-(a[-1]))
        a.append(i)
        
print(b)
            
            
    
