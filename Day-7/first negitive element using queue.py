l=list(map(int,input().split()))
k=int(input())
q=[]
r=[]
for i in range(len(l)-k+1):
    for j in range(i,i+k):
        if l[j]<0 and l[j] not in q:
            q.append(l[j])
    if len(q)!=0 and q[0]==l[i]:
        r.append(q[0])
        q.pop(0)
    elif len(q)!=0 and q[0]!=l[i]:
        r.append(q[0])
print(r)
