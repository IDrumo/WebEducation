def find_paragraph_page(pages, target_paragraph):
    left = 0
    right = len(pages) - 1
    step = 1

    print("Начинаем поиск параграфа", target_paragraph)
    print("=" * 40)

    while left <= right:
        middle = (left + right) // 2
        current_paragraph = pages[middle]

        print(f"Шаг {step}:")
        print(f"  Страницы для поиска: {left + 1}-{right + 1}")
        print(f"  Открываем страницу {middle + 1}, там параграф §{current_paragraph}")

        if current_paragraph == target_paragraph:
            print(f"  Нашли! Параграф §{target_paragraph} на странице {middle + 1}")
            print(f"  Всего шагов: {step}")
            return middle

        elif current_paragraph < target_paragraph:
            print(f"  §{target_paragraph} > §{current_paragraph}, ищем СПРАВА")
            left = middle + 1
        else:
            print(f"  §{target_paragraph} < §{current_paragraph}, ищем СЛЕВА")
            right = middle - 1

        step += 1
        print()

    print("Параграф не найден")
    return -1


pages = [i for i in range(1, 201)]
pages = [i // 2 + 1 for i in range(200)]

print("ПРОСТОЙ ПРИМЕР (линейный рост):")
print("=" * 40)
print(pages)
find_paragraph_page(pages, 48)