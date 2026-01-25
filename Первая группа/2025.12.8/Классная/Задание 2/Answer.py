def is_palindrome(text):
    # Приводим к нижнему регистру и убираем всё, кроме букв
    clean_text = ''.join(ch.lower() for ch in text if ch.isalpha())

    # Ставим два указателя
    left = 0
    right = len(clean_text) - 1

    # Пока указатели не встретились
    while left < right:
        if clean_text[left] != clean_text[right]:
            return "НЕТ, это не палиндром"
        left += 1  # Двигаем левый указатель вправо
        right -= 1  # Двигаем правый указатель влево

    return "ДА, это палиндром"


# Проверяем
print(is_palindrome("А роза упала на лапу Азора"))  # ДА
print(is_palindrome("Котёнок"))  # НЕТ