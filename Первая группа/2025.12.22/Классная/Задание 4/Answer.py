n, k = map(int, input().split())
time_available = 240 - k
left, right = 0, n
ans = 0

while left <= right:
    mid = (left + right) // 2
    total_time = 5 * mid * (mid + 1) // 2
    if total_time <= time_available:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)