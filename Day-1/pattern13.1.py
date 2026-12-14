n=5
p=1
q=n
for i in range(1,6):
    for j in range(1,6):
        if(j>=p and j<=q):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    if(p<=q):
        p+=1
        q-=1
   
   
