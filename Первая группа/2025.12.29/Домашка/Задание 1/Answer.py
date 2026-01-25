t = int(input())
results = []

# Максимальное значение для a и b: кубический корень из 10^12 ≈ 10000
MAX_VAL = 10000


# Функция для проверки, является ли число полным кубом
def is_perfect_cube(n):
    left, right = 1, MAX_VAL
    while left <= right:
        mid = (left + right) // 2
        cube = mid * mid * mid
        if cube == n:
            return True
        elif cube < n:
            left = mid + 1
        else:
            right = mid - 1
    return False


for _ in range(t):
    x = int(input())

    found = False
    # Перебираем a от 1 до MAX_VAL
    for a in range(1, MAX_VAL + 1):
        a_cube = a * a * a

        # Если куб a уже больше x, дальше проверять нет смысла
        if a_cube > x:
            break

        b_cube_needed = x - a_cube

        if b_cube_needed > 0:
            if is_perfect_cube(b_cube_needed):
                found = True
                break

    results.append("YES" if found else "NO")

# Выводим все результаты
print("\n".join(results))
