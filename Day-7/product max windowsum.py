l=list(map(int,input().split()))
res=1
mx=1
k=int(input())
for i in range(k):
    res*=l[i]
    mx=max(mx,res)
for j in range(k,len(l)):
    res*=l[j]//l[j-k]
    mx=max(mx,res)
print(mx)
        
       
