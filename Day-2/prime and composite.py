def prime(n):
    c=0
    for i in range(2,int(n**0.5)+1):
        if(n%i==0):
            c+=1
            break
    if(c==0):
        return 0
    else:
        return 1
l=list(map(int,input().split()))
j=len(l)-1
i=0
while(i<j):
    if(prime(l[i])==0):
        i+=1
    if(prime(l[j])==1):
        j-=1
    if(prime(l[i])==1 and prime(l[j])==0):
        l[i],l[j]=l[j],l[i]
print(l)
                                                                                                                   
