
d={'-':1,'+':1,'*':2,'/':2,'^':3}
r=""
s=input()
s=s[::-1]
t=[]

for i in range(len(s)):
    if s[i].isalpha():
        r+=s[i]
    elif len(t)==0:
        t.append(s[i])

    elif s[i]==')':
        t.append(s[i])
            

    elif s[i]=='(':
        while t[-1]!=')':
            r+=t.pop(-1)
        t.pop()
            
    else:
        while (len(t)>0 and t[-1]!=')'and (d[t[-1]]>d[s[i]] or (d[t[-1]]==d[s[i]] and s[i]!='^'))):
            r+=t.pop(-1)
            
                

        t.append(s[i])
                

while len(t)>0:
    r+=t.pop(-1)
        

print(r[::-1])



