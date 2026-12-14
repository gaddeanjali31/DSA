n=4
for i in range(5,1,-1):
    for j in range(0,9):
        if(j<=n-i+1):
            print(" ",end=" ")
        elif(j>n-i+1 and j<n+i-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
   
