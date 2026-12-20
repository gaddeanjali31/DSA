l=list(map(int,input().split()))
i=int(input())
j=int(input())
s=[]
sum=0
for k in l:
    
    sum+=k
    s.append(sum)

print(s[j]-s[i-1])
