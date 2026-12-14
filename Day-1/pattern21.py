n=4
p=n+1
for i in range(1,2*n):
    for j in range(1,6):
        if(j<p):
            print("*",end=" ")
        else:
            print("@",end=" ")
    print()
    if(i<n):
        p-=1
    else:
        p+=1
   
