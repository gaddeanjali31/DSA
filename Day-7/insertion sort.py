l = list(map(int, input().split()))

for i in range(1, len(l)):
    temp = l[i]
    pos = 0

    for j in range(i-1, -1, -1):
        if temp >= l[j]:
            pos = j + 1
            break

    for k in range(i, pos, -1):
        l[k] = l[k-1]

    l[pos] = temp

print(l)
