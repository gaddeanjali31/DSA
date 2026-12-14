p=4
q=6
for i in range(1,5):
    for j in range(1,10):
        if(j<=p):
            print("*",end=" ")
        elif(j>p and j<q):
            print("@",end=" ")
        else:
            print("$",end=" ")
    print()
    p-=1
    q+=1
