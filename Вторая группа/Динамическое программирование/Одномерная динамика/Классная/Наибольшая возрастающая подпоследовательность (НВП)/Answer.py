def LIS(nums):
    if not nums:
        return 0

    n = len(nums)
    dp = [1] * n  # dp[i] - длина НВП, заканчивающейся в i

    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

# Пример: nums = [10, 9, 2, 5, 3, 7, 101, 18]
# Ответ: 4 (например, [2, 5, 7, 101])