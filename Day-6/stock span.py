l=list(map(int,input().split()))
s=[]
for i in range(0,len(l)):
    f=0
    for j in range(i-1,-1,-1):
        
        if l[j]<l[i]:
            f+=1
        else:
        
            break
    f+=1   
  
    s.append(f)
    
print(s)
            
            
    
