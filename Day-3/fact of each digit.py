n=int(input())
def fact(n):
    if n==0:
        return 0
    else:
        return fact(n-1)*n
s=0
x=n
while(x!=0):
    r=x%10
    print(fact(r))
    s=s+fact(r)
    x=x//10
if(s==n):
    print("YES")
else:
    print("NO")
