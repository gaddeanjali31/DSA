l=list(map(int,input().split()))
a=[]
b=[]
for i in range(len(l)-1,-1,-1):
    while len(a)!=0 and l[i]<=a[-1]:
        a.pop()
    if len(a)==0:
        a.append(l[i])
        b.append(-1)
    elif a[-1]<l[i]:
        b.append(a[-1])
        a.append(l[i])
        
print(b[::-1])
            
            
    
