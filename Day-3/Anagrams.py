s1=input()
s2=input()
d={}
d=d.fromkeys(s1)
for i in s1:
    d[i]=s1.count(i)
for i in s2:
    if i in d.keys():
        d[i]-=1
    else:
        d[i]=s2.count(i)
f=0
for i in d.values():
    if i!=0:
        f=1
        break
if f==0:
    print("Anagram")
else:
    print("Not an anagram")
