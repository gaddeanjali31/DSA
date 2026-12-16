l=list(map(int,input().split()))
s=[]
for i in range(0,len(l)):
    f=0
    for j in range(i+1,len(l)):
        f=0
        if l[j]<l[i]:
            s.append(l[j])
            f=1
            break
        
    if f==0:
       s.append(-1)
    
print(s)
            
            
    
