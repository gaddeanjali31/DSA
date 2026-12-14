
def push(n):
    global top
    top+=1
    l.append(n)
    print(l)
def pop():
    global top
    if top==-1:
        print("empty")
    else:
        print(l[top])
        l.pop()
        top-=1
def seek():
    global top
    if top==-1:
        print("empty")
    else:
        print(l[top])
def display():
    for i in range(0,top+1):
        print(l[i])
    
def remove(n):
    global top
    c=l.index(n)
    if l[top]==n:
        top-=1
        print(l)
    else:
        temp=n
        for i in range(c,top):
            l[i]=l[i+1]
        l[top]=temp
        l.pop()
        top-=1
        print(l)
        
l=[]
c=int(input())
top=-1
for i in range(1,c+1):
    a=input().split()
    match int(a[0]):
        case 1:
            push(int(a[1]))
        case 2:
            pop()
        case 3:
            seek()
        case 4:
            display()
        case 5:
            remove(int(a[1]))
        case _:
            print("invalid")
            print(l)
        
