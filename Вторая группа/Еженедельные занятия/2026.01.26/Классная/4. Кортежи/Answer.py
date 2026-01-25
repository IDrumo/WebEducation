# Задача 4.1: Использование кортежей как неизменяемых ключей словаря
# Создать кэш результатов для функции с несколькими аргументами
cache = {}


def expensive_operation(a, b, operation):
    # Используем кортеж (a, b, operation) как ключ
    key = (a, b, operation)
    if key in cache:
        print(f"  Используем кэшированный результат для {key}")
        return cache[key]

    # Выполняем "дорогую" операцию
    if operation == "add":
        result = a + b
    elif operation == "multiply":
        result = a * b
    else:
        result = None

    cache[key] = result
    print(f"  Вычисляем и кэшируем результат для {key}")
    return result


# Тестируем
print("Кэширование с кортежами как ключами:")
print(f"Результат: {expensive_operation(5, 3, 'add')}")
print(f"Результат: {expensive_operation(5, 3, 'multiply')}")
print(f"Результат: {expensive_operation(5, 3, 'add')}")  # Должен взять из кэша


# Задача 4.2: Распаковка кортежей и возврат нескольких значений из функции
def get_min_max(numbers):
    """Возвращает минимальное и максимальное значение вместе с их индексами"""
    if not numbers:
        return None, None, -1, -1

    min_val = max_val = numbers[0]
    min_idx = max_idx = 0

    for i, num in enumerate(numbers[1:], 1):
        if num < min_val:
            min_val, min_idx = num, i
        if num > max_val:
            max_val, max_idx = num, i

    return min_val, max_val, min_idx, max_idx  # Возвращаем кортеж из 4 значений


data = [45, 23, 78, 12, 89, 34]
minimum, maximum, min_index, max_index = get_min_max(data)  # Распаковка кортежа
print(f"Минимум: {minimum} на позиции {min_index}")
print(f"Максимум: {maximum} на позиции {max_index}")