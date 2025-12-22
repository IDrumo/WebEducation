def min_cost_climbing_stairs(cost):
    n = len(cost)
    dp = [0] * (n + 1)
    # Базовые случаи: можно начать с 0 или 1 ступеньки бесплатно
    dp[0] = 0
    dp[1] = 0

    for i in range(2, n + 1):
        # Чтобы попасть на i, можно прийти с i-1 или i-2
        dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])

    return dp[n]

# Пример: cost = [10, 15, 20]
# dp[0]=0, dp[1]=0, dp[2]=min(0+15, 0+10)=10, dp[3]=min(10+20, 0+15)=15
# Ответ: 15