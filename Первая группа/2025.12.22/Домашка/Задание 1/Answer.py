time = 4 * 60  # Минут до нового года
k = 5  # время добраться до места
n = 10  # количество задач


def linear_solution(n, k, all_time):
    time_available = all_time - k
    total = 0
    for i in range(1, n + 1):
        total += 5 * i
        if total > time_available:
            return i - 1
    return n


def binary_search_solution(n, k, all_time):
    time_available = all_time - k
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

    return ans

