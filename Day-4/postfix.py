

d={'-':1,'+':1,'*':2,'/':2,'^':3,'(':-1,')':-1}

s=input()
r=""
t=[]
top=-1

for i in range(len(s)):
    if s[i].isalpha():
        r+=s[i]

    elif s[i]=='(':
        t.append(s[i])
        top+=1

    elif s[i]==')':
        while top>=0 and t[top]!='(':
            r+=t[top]
            t.pop()
            top-=1
        if top>=0:
            t.pop()
            top-=1

    else:
        if len(t)==0:
            t.append(s[i])
            top+=1
        else:
            while top>=0 and t[top]!='(':
                if d[t[top]]>=d[s[i]]:
                    r+=t[top]
                    t.pop()
                    top-=1
                else:
                    break

            t.append(s[i])
            top+=1

while top>=0:
    r+=t[top]
    t.pop()
    top-=1

print(r)

