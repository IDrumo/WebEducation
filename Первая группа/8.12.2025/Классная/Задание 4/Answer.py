def closest_sum(numbers, target):
    numbers.sort()  # На всякий случай сортируем
    left = 0
    right = len(numbers) - 1
    best_sum = numbers[left] + numbers[right]  # Начальное предположение

    while left < right:
        current_sum = numbers[left] + numbers[right]

        # Если нашли идеальную сумму, можно сразу вернуть её
        if current_sum == target:
            return target

        # Проверяем, стала ли текущая сумма ближе к цели, чем лучшая
        if abs(current_sum - target) < abs(best_sum - target):
            best_sum = current_sum

        # Двигаем указатели
        if current_sum < target:
            left += 1
        else:
            right -= 1

    return best_sum


# Проверяем
print(closest_sum([-2, 0, 1, 3, 5], 4))  # 4
print(closest_sum([1, 2, 4, 8], 6))  # 6
print(closest_sum([1, 3, 5, 9], 10))  # 10 (1+9)

# print(len('adjfhk'))

str = 'ajhk asfasd'.split()
print(type(str[0]))

print(str[0][0])