l=list(map(int,input().split()))
s=[]
f=0
for i in range(0,len(l)):
    for j in range(i-1,-1,-1):
        f=0
        if l[j]>l[i]:
            s.append(l[j])
            f=1
            break
        
    if f==0:
       s.append(-1)

    
print(s)
            
            
    
