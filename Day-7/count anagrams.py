
        


            

s=input()
t=input()

d={}
cnt=0
k=len(t)

d=d.fromkeys(t,0)

for i in d.keys():
    d[i]=t.count(i)

for i in range(len(s)-k+1):
    d1=d.copy()
    c=0

    for j in range(i,i+k):
        if s[j] in d1:
            d1[s[j]]-=1
        else:
            break

    for v in d1.values():
        if v==0:
            c+=1

    if c==len(d):
        cnt+=1

print(cnt)
