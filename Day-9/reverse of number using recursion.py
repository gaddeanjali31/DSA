import math
def rev(n,d,res):
    if n==0:
        return res
    else:
        
        return rev(n//10,d-1,res+(n%10)*(10**(d-1)))
n=int(input())
d=int(math.log10(n))+1
res=0
c=rev(n,d,res)
print(c)
