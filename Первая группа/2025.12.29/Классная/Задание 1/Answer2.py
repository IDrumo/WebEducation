n = int(input())
m = int(input())
a = [int(input()) for _ in range(n)]

max_a = max(a)
sum_a = sum(a)

# Формула для минимального k:
# k_min = max(максимальная заполненность, средняя заполненность после прихода всех)
k_min = max(max_a, (sum_a + m + n - 1) // n)
k_max = max_a + m

print(k_min, k_max)