n = int(input())
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
v = int(input()) - 1  # Переходим к нумерации с 0
count = 0
for j in range(n):
    if j != v and matrix[v][j] == 1:  # Исключаем проверку "дружбы с собой"
        count += 1
print(count)