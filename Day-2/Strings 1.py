s=input()
l=" "
for i in s:
    if(i.isalpha()):
        l=l+i
l=l[::-1]
j=0
o=""
x=""
for i in s:
    if(i.isalpha()):
        o=o+x[::-1]
        x=""
        o=o+l[j]
        j+=1
    elif(i.isdigit()):
        x=x+i
        if(s[-1]==i):
             o=o+x[::-1]
print(o)
