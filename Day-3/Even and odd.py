l=list(map(int,input().split()))
j=len(l)-1
i=0
while(i<j):
    if(l[i]%2==0):
        i+=1
    if(l[j]%2!=0):
        j-=1
    if(l[i]%2!=0 and l[j]%2==0):
        x=l[i]
        l[i]=l[j]
        l[j]=x
print(l)
    
