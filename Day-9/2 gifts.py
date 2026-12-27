l=list(map(int,input().split()))
k=int(input())
t=[]
i,j=0,0
mx=0
while j<len(l):
    t.append(l[j])
    while len(set(t))>k:
        t.pop(0)
        i+=1
    if len(set(t))==k:
        mx=max(mx,j-i+1)
    j+=1
print(mx)
             
