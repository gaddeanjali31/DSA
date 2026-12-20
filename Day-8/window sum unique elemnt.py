l=list(map(int,input().split()))
k=int(input())
cnt=0
t=l[0:3]
if len(set(t))==k:
    cnt+=1
t.pop(0)
for i in range(k,len(l)):
    t.append(l[i])
    if len(set(t))==k:
        cnt+=1
    t.pop(0)
print(cnt)
    
