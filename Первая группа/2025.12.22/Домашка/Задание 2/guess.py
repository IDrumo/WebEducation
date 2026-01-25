t = int(input())
for i in range(t):
    n = int(input())
    if n % 4 == 0: mi = n // 4
    else: mi = (n - 2) // 4 + 1
    print(mi)