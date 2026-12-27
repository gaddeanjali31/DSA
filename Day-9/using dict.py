l=list(map(int,input().split()))
k=int(input())
t={}
i,j=0,0
mx=0
while j<len(l):
    if l[j] not in t:
        t[l[j]]=1
    else:
        t[l[j]]+=1
    
    
    while len(t)>k:
        t[l[i]]-=1
        if t[l[i]]==0:
            t.pop(l[i])
        i+=1
    if len(t)==k:
        mx=max(mx,j-i+1)
    j+=1
print(mx)
             
