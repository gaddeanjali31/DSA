def lt(l,i,t):
    if l[i]<t or len(l)==0:
        l.insert(i+1,t)
        return l
    else:
        
        lt(l,i-1,t)
        return l
l=[2,4,5]
print(lt(l,len(l)-1,3))
