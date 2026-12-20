l=list(map(int,input().split()))
k=int(input())
cnt=0
sum=0
i=0
j=0
while j<len(l):
    sum+=l[j]
    while sum>k:
        sum-=l[i]
        i+=1
            
    if sum<=k:
       
        j+=1
        if sum==k:
            cnt+=1
        
            
           
            
        
print(cnt)
            
