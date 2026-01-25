k = int(input())

xi = []
for _ in range(k):
    xi.append(int(input()))

flag = False
for x in xi:
    for a in range(x):
        for b in range(x):
            if a**3 + b**3 == x:
                flag = True
                break

if flag:
    print("YES")
else:
    print("NO")

