import math

n, m, k = map(int, input().split())
distance = m + 1

d = math.gcd(k, n)

if distance % d != 0:
    print(-1)
else:
    a = k // d
    b = distance // d
    mod = n // d

    # Находим обратный элемент к 'a' по модулю 'mod'
    # Так как gcd(a, mod) = 1, можно использовать pow
    inv = pow(a, -1, mod)

    t = (b * inv) % mod
    print(t)