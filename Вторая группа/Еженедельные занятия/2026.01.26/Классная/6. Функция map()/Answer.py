# Задача 6.1: Преобразование типов данных с помощью map()
# Преобразовать список строк в список чисел, обработав ошибки
def safe_float_conversion(s):
    """Безопасное преобразование строки в float"""
    try:
        return float(s)
    except (ValueError, TypeError):
        return None

string_numbers = ["3.14", "2.71", "abc", "100", "42.0", "invalid"]
converted = list(map(safe_float_conversion, string_numbers))
print(f"Строки: {string_numbers}")
print(f"Преобразованные числа: {converted}")

# Задача 6.2: Применение map() к нескольким спискам
# Вычислить поэлементную сумму двух списков
list1 = [1, 2, 3, 4, 5]
list2 = [10, 20, 30, 40, 50]

sums = list(map(lambda x, y: x + y, list1, list2))
print(f"Первый список: {list1}")
print(f"Второй список: {list2}")
print(f"Поэлементная сумма: {sums}")

# Задача 6.3: map() с пользовательскими функциями
# Применить разные математические операции к числам в зависимости от их четности
def process_number(num):
    if num % 2 == 0:
        return num ** 2  # Квадрат для четных
    else:
        return num ** 0.5  # Корень для нечетных

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
processed = list(map(process_number, numbers))
print(f"Исходные числа: {numbers}")
print(f"Обработанные: {processed}")

# Задача 6.4: map() с методами объектов
# Привести все строки в списке к верхнему регистру и убрать пробелы
names = ["  alice  ", "BOB", "  Charlie  ", "david", "EVE  "]
cleaned_names = list(map(str.strip, map(str.title, names)))
print(f"Исходные имена: {names}")
print(f"Очищенные имена: {cleaned_names}")