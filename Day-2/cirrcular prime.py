import math
def circle(n):
    d=int(math.log10(n)+1)
    r=(n%10)*(10**(d-1))+n//10
    return r
def prime(n):
    c=0
    for i in range(2,int(n**0.5)+1):
        if(n%i==0):
            c+=1
            break
    if(c==0):
        return True
    else:
        return False
n=int(input())
m=n
t=0
while(prime(m)):
    x=circle(m)
    if(x==n):
        t=1
        break
    m=x
if(t==1):
    print("Circular prime")
else:
    print("Not a circular prime")
        
    
