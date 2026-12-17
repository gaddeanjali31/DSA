l=list(map(int,input().split()))
sum=0
mx=0
k=int(input())
for i in range(k):
    sum+=l[i]
    mx=max(mx,sum)
for j in range(k,len(l)):
    sum+=l[j]-l[j-k]
    mx=max(mx,sum)
print(mx)
        
       
