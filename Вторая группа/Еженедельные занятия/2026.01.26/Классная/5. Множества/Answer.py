# Задача 5.1: Удаление дубликатов и поиск общих элементов
# Найти общие друзья у двух пользователей
alice_friends = {"Bob", "Charlie", "David", "Eve", "Frank"}
bob_friends = {"David", "Eve", "George", "Helen", "Charlie"}

common_friends = alice_friends & bob_friends  # Пересечение
all_friends = alice_friends | bob_friends  # Объединение
only_alice_friends = alice_friends - bob_friends  # Разность

print(f"Общие друзья Алисы и Боба: {common_friends}")
print(f"Все друзья вместе: {all_friends}")
print(f"Только друзья Алисы: {only_alice_friends}")

# Задача 5.2: Проверка уникальности и быстрый поиск
# Проверить, содержит ли список повторяющиеся элементы (эффективно)
def has_duplicates(lst):
    """Проверка на дубликаты с использованием множества"""
    seen = set()
    for item in lst:
        if item in seen:  # Поиск в множестве O(1)
            return True
        seen.add(item)
    return False

def has_duplicates_one_line(lst):
    """Альтернативная реализация: сравнение длин"""
    return len(lst) != len(set(lst))

test_list = [1, 2, 3, 4, 5, 2, 6]
print(f"Список {test_list} содержит дубликаты: {has_duplicates(test_list)}")
print(f"Альтернативная проверка: {has_duplicates_one_line(test_list)}")

# Задача 5.3: Множества для фильтрации
# Отфильтровать стоп-слова из текста
stop_words = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for"}
text = "The quick brown fox jumps over the lazy dog and runs to the forest"
words = text.lower().split()

filtered_words = [word for word in words if word not in stop_words]
print(f"Исходный текст: {text}")
print(f"Без стоп-слов: {' '.join(filtered_words)}")