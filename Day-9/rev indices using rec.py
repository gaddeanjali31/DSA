def rev(l,i,j):
    if i>=j:
        return
    else:
        l[i],l[j]=l[j],l[i]
        rev(l,i+1,j-1)
        return l
print(rev([2,3,4],0,2))
