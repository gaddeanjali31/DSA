n=4
for i in range(1,5):
    for j in range(1,10):
        if(j<=n-i+1):
            print(" ",end=" ")
        elif(j>n-i+1 and j<n+i+1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    p-=1
    q+=1
