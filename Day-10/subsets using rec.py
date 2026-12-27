def p(l,t,res):
    if len(l)==0:
        res.append(t)
        return 
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    l1=l.copy()
    l1.pop(0)
    p(l1,t1,res)
    p(l1,t2,res)
    return res
print(p([4,1,2],[],[]))
