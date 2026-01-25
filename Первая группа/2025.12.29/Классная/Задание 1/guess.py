n = int(input())
m = int(input())
a = [int(input()) for _ in range(n)]

k_max = max(a) + m
k_min = max(max(a), (m + sum(a) + n - 1)//n)

print(k_min)
print(k_max)

# left = max(a)
# right = max(a) + m
#
# while left <= right:
#     middle = (left + right) // 2
#
#     if (True):
#         right = middle
#     else:
#         left = middle + 1

