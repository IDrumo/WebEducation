# Задача 7.1: Статистика текста с использованием разных коллекций
def text_statistics(text):
    """Анализ текста с возвратом статистики в разных структурах"""
    words = text.lower().split()

    # Используем список для порядка слов
    word_list = [word.strip(".,!?") for word in words]

    # Используем множество для уникальных слов
    unique_words = set(word_list)

    # Используем словарь для частоты слов
    word_freq = {}
    for word in word_list:
        word_freq[word] = word_freq.get(word, 0) + 1

    # Используем кортеж для возврата нескольких значений
    return (
        len(word_list),  # Общее количество слов
        len(unique_words),  # Количество уникальных слов
        word_freq,  # Частота слов
        max(word_freq.items(), key=lambda x: x[1]) if word_freq else (None, 0)  # Самое частотное слово
    )


sample_text = "Python is great. Python is powerful. Python is easy to learn."
total_words, unique_count, frequencies, (most_common, freq) = text_statistics(sample_text)

print(f"Текст: {sample_text}")
print(f"Всего слов: {total_words}")
print(f"Уникальных слов: {unique_count}")
print(f"Частота слов: {frequencies}")
print(f"Самое частое слово: '{most_common}' ({freq} раз)")

# Задача 7.2: Обработка данных CSV-подобной строки
csv_data = "name,age,city\nAlice,30,New York\nBob,25,London\nCharlie,35,Tokyo"

# Преобразуем CSV в список словарей
lines = csv_data.strip().split('\n')
headers = lines[0].split(',')
data = []

for line in lines[1:]:
    values = line.split(',')
    # Используем zip и dict comprehension для создания словаря
    row_dict = {header: value for header, value in zip(headers, values)}
    data.append(row_dict)

print("\nОбработка CSV-подобных данных:")
for row in data:
    print(f"  {row}")