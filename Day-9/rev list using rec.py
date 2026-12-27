def rev(l):
    if len(l)==1:
        return
    else:
        x=l.pop()
        rev(l)
        l.insert(0,x)
        return l
print(rev([2,3,4]))
