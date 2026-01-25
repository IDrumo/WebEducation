# Задача 1.1: Использование break и continue в списках
# Найти сумму элементов списка до первого отрицательного числа
numbers = [5, 10, 3, -2, 8, 15, -4, 6]
sum_before_negative = 0
for num in numbers:
    if num < 0:
        break  # Прерываем цикл при встрече отрицательного числа
    sum_before_negative += num
print(f"Сумма до первого отрицательного: {sum_before_negative}")

# Задача 1.2: Использование continue с условиями
# Удвоить только положительные четные числа в списке
numbers = [1, 2, 3, -4, 5, 6, -8, 7, 0]
result = []
for num in numbers:
    if num <= 0:
        continue  # Пропускаем неположительные числа
    if num % 2 != 0:
        result.append(num)  # Нечетные оставляем как есть
        continue
    result.append(num * 2)  # Удваиваем четные положительные
print(f"Результат обработки: {result}")

# Задача 1.3: Использование return в функции обработки списка
# Найти индекс первого числа, кратного 7, или вернуть -1
def find_first_multiple_of_7(lst):
    for i, num in enumerate(lst):
        if num % 7 == 0:
            return i  # Досрочный возврат из функции
    return -1  # Возврат если ничего не найдено

numbers = [1, 14, 3, 21, 5, 28]
index = find_first_multiple_of_7(numbers)
print(f"Индекс первого кратного 7: {index}")