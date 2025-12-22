def minDistance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Базовые случаи
    for i in range(m + 1):
        dp[i][0] = i  # удалить все символы из word1
    for j in range(n + 1):
        dp[0][j] = j  # вставить все символы в word2

    # Заполнение таблицы
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]  # символы совпадают
            else:
                dp[i][j] = min(
                    dp[i - 1][j] + 1,  # удаление
                    dp[i][j - 1] + 1,  # вставка
                    dp[i - 1][j - 1] + 1  # замена
                )

    return dp[m][n]

# Пример: word1 = "horse", word2 = "ros"
# Ответ: 3 (horse → rorse → rose → ros)