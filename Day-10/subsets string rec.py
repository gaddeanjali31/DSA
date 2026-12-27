def p(l,t,res):
    if len(l)==0:
        res.append(t)
        return 
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    
    p(l[1:],t1,res)
    p(l[1:],t2,res)
    return res
print(p("abc",[],[]))
