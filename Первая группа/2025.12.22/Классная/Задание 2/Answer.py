def guess_number_game():
    """Компьютер угадывает число, загаданное пользователем"""
    print("=" * 50)
    print("ИГРА 'УГАДАЙ ЧИСЛО'")
    print("Загадайте число от 1 до 100, а компьютер попробует угадать!")
    print("Вводите: 'больше', 'меньше' или 'угадал'")
    print("=" * 50)

    left = 1
    right = 100
    attempts = 0

    input("Загадали число? Нажмите Enter, когда будете готовы...")

    while left <= right:
        middle = (left + right) // 2
        attempts += 1

        print(f"\nПопытка {attempts}: Компьютер думает, что это {middle}")
        answer = input("Ваш ответ (больше/меньше/угадал): ").lower().strip()

        if answer == "угадал":
            print(f"Ура! Компьютер угадал число {middle} за {attempts} попыток!")
            return
        elif answer == "больше":
            left = middle + 1
            print(f"  Хорошо, ищем между {middle + 1} и {right}")
        elif answer == "меньше":
            right = middle - 1
            print(f"  Хорошо, ищем между {left} и {middle - 1}")
        else:
            print("  Пожалуйста, введите 'больше', 'меньше' или 'угадал'")
            attempts -= 1  # Не считаем некорректную попытку

    print("🤔 Что-то пошло не так... Вы не ошиблись в ответах?")


# Запуск игры
guess_number_game()  # Раскомментируйте, чтобы поиграть!