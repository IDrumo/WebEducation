n = str(input())

ans = ''
while n != 0:
    ost = n % 2
    ans = str(ost) + ans
    n = n // 2

print(ans[-2:])

