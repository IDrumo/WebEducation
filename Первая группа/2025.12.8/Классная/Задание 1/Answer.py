def find_pair(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:  # Указатели не должны совпадать (числа должны быть разные)
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return f"ДА ({numbers[left]} + {numbers[right]} = {target})"
        elif current_sum < target:
            left += 1  # Сумма мала, берём большее число слева
        else:
            right -= 1  # Сумма велика, берём меньшее число справа

    return "НЕТ, такой пары нет"


# Проверяем
numbers = [1, 3, 5, 8, 12]
print(find_pair(numbers, 13))  # ДА (5 + 8 = 13)
print(find_pair(numbers, 20))  # ДА (8 + 12 = 20)
print(find_pair(numbers, 2))  # НЕТ