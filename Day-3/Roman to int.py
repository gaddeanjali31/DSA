s=input()
d={'M':1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1}
n=0
l=len(s)
for i in range(0,l):
    if(i+1<l and d[s[i]]<d[s[i+1]]):
        n=n-d[s[i]]
    else:
        n=n+d[s[i]]
print(n)
