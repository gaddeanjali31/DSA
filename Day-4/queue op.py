
def en(n):
    global r
    r+=1
    l.append(n)
    print(l)
def de():
    global f
    if f!=0:
        print(l[f])
        f+=1
        l.pop(f)
        
def display():
    global f
    global r
    if f==0 and r==-1:
        print("empty")
    else:
        for i in range(f,r+1):
            print(l[i],sep=" ")
    
def remove(n):
    global f
    global r
    c=l.index(n)
    temp=n
    for i in range(c,r):
        l[i]=l[i+1]
    l[r]=temp
    l.pop(r)
    r-=1
    print(l[f:r+1])
        
l=[]
c=int(input())
f,r=0,-1
for i in range(1,c+1):
    a=input().split()
    match int(a[0]):
        case 1:
            en(int(a[1]))
        case 2:
            de()
        case 3:
            display()
        case 4:
            remove(int(a[1]))
        case _:
            print("invalid")
            print(l)
        
