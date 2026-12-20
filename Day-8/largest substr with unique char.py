l=input()
i=0
s=[]
mx=0
for j in range(len(l)):
    s.append(l[j])
    if len(set(s))==j-i+1:
        mx=max(mx,j-i+1)
        u=l[i:j+1]
    elif len(set(s))<j-i+1:
        s.pop(0)
        i+=1
print(u)
    
       
