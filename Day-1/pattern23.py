n,p,q=4,4,4
for i in range(0,9):
    for j in range(0,9):
        if(j<=p):
            print("*",end=" ")
        elif(j>p and j<q):
            print("@",end=" ")
        else:
            print("*",end=" ")
    print()
    if(i<n):
        p-=1
        q+=1
    else:
        p+=1
        q-=1
   
   
