# Автоматическая версия (для демонстрации)
def auto_guess_number(secret_number):
    """Автоматическая демонстрация, как компьютер угадывает число"""
    print(f"\nДЕМОНСТРАЦИЯ: Компьютер угадывает число {secret_number}")
    print("-" * 40)

    left = 1
    right = 100
    attempts = 0

    while left <= right:
        middle = (left + right) // 2
        attempts += 1

        print(f"Шаг {attempts}: Компьютер предлагает {middle}")

        if middle == secret_number:
            print(f"  ✓ Угадал! Число {secret_number} найдено за {attempts} попыток!")
            return attempts
        elif middle < secret_number:
            print(f"  Число {secret_number} > {middle} → ищем справа ({middle + 1}..{right})")
            left = middle + 1
        else:
            print(f"  Число {secret_number} < {middle} → ищем слева ({left}..{middle - 1})")
            right = middle - 1


# Демонстрация для чисел из примера
print("\n" + "=" * 50)
print("АВТОМАТИЧЕСКАЯ ДЕМОНСТРАЦИЯ ИГРЫ:")
print("=" * 50)

# Пример из объяснения (число 31)
auto_guess_number(31)

print("\n" + "-" * 30)
print("Попробуем угадать число 73:")
auto_guess_number(73)