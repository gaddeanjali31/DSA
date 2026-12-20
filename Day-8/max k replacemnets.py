l=list(map(int,input().split()))
k=int(input())
mx,c=0,0
j,i=0,0
while j<len(l):
    if l[j]==0:
        c+=1
    j+=1

    while c>k:
        if l[i]==0:
            c-=1
        i+=1
    if c==k:
        mx=max(mx,j-i)
        
        
print(mx)


        
        

            
