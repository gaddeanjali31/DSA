n=int(input())
m=2
x=0
while(True):
    if(m==2 or m==3 or m==5 or m==7):
        x+=1
    else:
        c=0
        for i in range(2,int(m**0.5)+1):
            if(m%i==0):
                c+=1
                break
        if(c==0):
            x+=1
    if(x==n):
        print(m)
        break
    m+=1
