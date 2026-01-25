# Задача 2.1: Обратный порядок и шаг в срезах
# Перевернуть строку и получить каждый второй символ в обратном порядке
text = "PythonProgramming"
reversed_text = text[::-1]  # Полный разворот
every_second_reversed = text[::-2]  # Каждый второй символ с конца
print(f"Исходный текст: {text}")
print(f"Перевернутый: {reversed_text}")
print(f"Каждый второй с конца: {every_second_reversed}")

# Задача 2.2: Изменение части списка через срезы
# Заменить среднюю треть списка на нули, сохраняя оригинальную длину
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
n = len(numbers)
start = n // 3
end = 2 * n // 3
numbers[start:end] = [0] * (end - start)  # Заменяем срез
print(f"Список после замены средней трети: {numbers}")

# Задача 2.3: Создание копии списка через срезы
# Показать разницу между присваиванием и срезным копированием
original = [[1, 2], [3, 4]]
reference = original  # Просто ссылка на тот же объект
shallow_copy = original[:]  # Поверхностная копия (копия только первого уровня)

original[0].append(99)  # Меняем вложенный список
print(f"Original: {original}")
print(f"Reference: {reference}")  # Изменится
print(f"Shallow copy: {shallow_copy}")  # Тоже изменится, так как копия не глубокая