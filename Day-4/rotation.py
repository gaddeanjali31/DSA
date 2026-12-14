n=int(input())
l=[2,4,7,8]
temp=l[n]
for i in range(n,len(l)-1):
    l[i]=l[i+1]
l[len(l)-1]=temp
print(l)
