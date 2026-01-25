n = input().strip()  # Читаем строку, удаляя пробелы

# Берём последние две цифры, если длина >= 2, иначе берём всю строку
if len(n) >= 2:
    last_two_digits = int(n[-2:])
else:
    last_two_digits = int(n)

remainder = last_two_digits % 4  # Остаток от деления на 4

# Преобразуем остаток в двоичное представление с двумя знаками
audience_number = format(remainder, '02b')
print(audience_number)