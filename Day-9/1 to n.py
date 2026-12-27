def p(n):
    if n==0:
        return
    p(n-1)
    print(n)
p(4)
