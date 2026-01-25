# Чтение входных данных
n = int(input())
m = int(input())
a = [int(input()) for _ in range(n)]

max_a = max(a)
sum_a = sum(a)

# Бинарный поиск для минимального k
left = max_a  # k не может быть меньше максимального исходного значения
right = max_a + m  # максимально возможное значение (если всех посадить на одну лавочку)

while left < right:
    mid = (left + right) // 2

    # Считаем, сколько человек можно разместить, не превышая mid
    total_seats = 0
    for people in a:
        if people < mid:
            total_seats += mid - people

    # Если можем разместить всех m человек
    if total_seats >= m:
        right = mid  # пробуем меньшие значения
    else:
        left = mid + 1  # нужно увеличить k

k_min = left
k_max = max_a + m

print(k_min, k_max)
