def find_book(books, target_author):
    left = 0
    right = len(books) - 1
    steps = 0

    print(f"Ищем книгу автора '{target_author}'")
    print("Список книг на полке:")
    for i, book in enumerate(books):
        print(f"  Место {i + 1}: {book}")
    print("-" * 40)

    while left <= right:
        steps += 1
        middle = (left + right) // 2
        current_book = books[middle]

        print(f"\nШаг {steps}:")
        print(f"  Ищем между книгами на местах {left + 1} и {right + 1}")
        print(f"  Смотрим место {middle + 1}: автор '{current_book}'")

        if current_book == target_author:
            print(f"  Нашли! Книга '{target_author}' на месте {middle + 1}")
            print(f"  Потребовалось шагов: {steps}")
            return middle + 1, steps

        # Сравниваем строки (авторов) по алфавиту
        elif current_book < target_author:
            print(f"  '{target_author}' > '{current_book}' (по алфавиту дальше)")
            print(f"  -> Ищем СПРАВА (места {middle + 2}..{right + 1})")
            left = middle + 1
        else:
            print(f"  '{target_author}' < '{current_book}' (по алфавиту раньше)")
            print(f"  -> Ищем СЛЕВА (места {left + 1}..{middle})")
            right = middle - 1

    print(f"\nКнига автора '{target_author}' не найдена на полке")
    return -1, steps


# Список книг из задания
books = [
    "Аксенов", "Берестов", "Волков", "Гайдар", "Драгунский",
    "Есенин", "Житков", "Иванов", "Коваль", "Маршак",
    "Носов", "Олеша", "Паустовский", "Толстой", "Чехов"
]

# Запускаем поиск
position, steps = find_book(books, "Носов")

# author = input("\nВведите автора для поиска: ")
# find_book(books, author)