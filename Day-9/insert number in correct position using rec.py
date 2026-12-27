def lt(l,t):
    if l[-1]<t or len(l)==0:
        l.append(t)
        return
    else:
        x=l[-1]
        l.pop()
        lt(l,t)
        l.append(x)
        return l
l=[2,4,5]
print(lt(l,3))
