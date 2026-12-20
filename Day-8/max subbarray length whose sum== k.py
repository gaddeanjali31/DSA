l=list(map(int,input().split()))
k=int(input())

sum=0
i=0
j=0
mx=0
while j<len(l):
    sum+=l[j]
    while sum>k:
        sum-=l[i]
        i+=1
            
    if sum<=k:
       
        j+=1
        if sum==k:
            if len(l[i:j])>mx:
                
                mx=len(l[i:j])
                t=l[i:j]
              
        
            
           
            
        
print(t)
            
