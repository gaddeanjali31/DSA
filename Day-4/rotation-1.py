n,s=map(int,input().split())
l=[5,10,15,20,25]
temp=l[n]
for i in range(n,s+1):
    l[i]=l[i+1]
l[s]=temp
print(l)
