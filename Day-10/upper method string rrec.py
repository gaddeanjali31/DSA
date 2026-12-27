def p(i,t,res):
    if len(l)==i:
        res.append(t)
        return 
    t1=t.copy()
    t2=t.copy()
    t1.append(l[i].upper())
    t2.append(l[i].lower())
    p(i+1,t1,res)
    p(i+1,t2,res)
    return res
l="abc"
print(p(0,[],[]))
