l=list(map(int,input().split()))
t=[]
for i in range(len(l)):
    for j in range(i+1,len(l)-1):
       if l[i]>l[j]:
           t.append(l[j]*(j-1))
       else:
           break
print(t)
print(max(t))
            
       
       
       
