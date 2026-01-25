# Бинарный поиск в отсортированном списке
def binary_search(mas, target):
    left = 0  # Левый указатель (начало)
    right = len(mas) - 1  # Правый указатель (конец)

    while left <= right:
        middle = (left + right) // 2  # Находим середину (целочисленное деление)

        if mas[middle] == target:  # Ура! Нашли!
            return middle
        elif mas[middle] < target:  # Искомое число справа
            left = middle + 1  # Сдвигаем левую границу
        else:  # Искомое число слева
            right = middle - 1  # Сдвигаем правую границу

    return -1  # Если не нашли


# Пример использования
# numbers = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
# number_to_find = 11
#
# result = binary_search(numbers, number_to_find)
#
# if result != -1:
#     print(f"Число {number_to_find} найдено на позиции {result}")
# else:
#     print("Число не найдено")