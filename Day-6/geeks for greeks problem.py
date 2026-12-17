s=input()
pos=int(input())
a=[]
b=[0]*len(s)
c=0
for i in range(len(s)):
    if  s[pos]==']':
        b[pos]=pos
        break
    if s[i]!=']':
        a.append(i)
    else:
        while len(a)!=0 and s[i]==']' and s[a[-1]]!='[':
            c=i
            t=int(a.pop())
            b[t]=c
        t=int(a.pop())
        b[t]=c
    
print(b[pos])
          
    
