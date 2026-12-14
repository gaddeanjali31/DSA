
def en(n):
    global l1,l2
    l2.append(n)

    while len(l1)>0:
        l2.append(l1.pop(0))

    l1,l2=l2,l1
    print(l1)

def de():
    if len(l1)==0:
        print("empty")
    else:
        l1.pop(0)
        print(l1)

l1,l2=[],[]
c=int(input())

for i in range(c):
    a=input().split()

    match int(a[0]):
        case 1:
            en(int(a[1]))
        case 2:
            de()
        case _:
            print("invalid")
