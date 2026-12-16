s=input()
s=s[::-1]
l=[]
r=""
for i in range(len(s)):
    if s[i].isalpha():
        l.append(s[i])
    else:
        a=l.pop(-2)
        b=l.pop(-1)
        r="("+b+s[i]+a+")"
        l.append(r)
print(l[0])
