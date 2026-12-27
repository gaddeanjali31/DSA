def p(i,t,res):
    if len(l)==i:
        res.append(t)
        return 
    t1=t.copy()
    t2=t.copy()
    t1.append(l[i])
    
    p(i+1,t1,res)
    p(i+1,t2,res)
    return res
l=[2,3,4]
print(p(0,[],[]))
