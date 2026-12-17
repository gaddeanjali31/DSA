l = list(map(int, input().split()))
k = int(input())

r1 = []
r2 = []

for i in range(len(l)-k+1):
    mx = l[i]
    mn = l[i]

    for j in range(i, i+k):
        mx = max(mx, l[j])
        mn = min(mn, l[j])

    r1.append(mx)
    r2.append(mn)

print(r1)
print(r2)
