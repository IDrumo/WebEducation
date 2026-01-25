t = int(input())
nums = []
for _ in range(t):
    nums.append(int(input()))

for n in nums:
    mi = n // 4 if (n % 4 == 0) else (n - 2) // 4 + 1
    print(mi)
