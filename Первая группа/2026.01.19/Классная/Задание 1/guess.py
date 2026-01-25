n, m, k = map(int, input().split())
otv = 0

for _ in range(n):
    if m % k == 0:
        print(m//k)
        break
    elif m != 0 and m > 0:
        m -= k
        otv += 1
    else:
        print('-1')
        break