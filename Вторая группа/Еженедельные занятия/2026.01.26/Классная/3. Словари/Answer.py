# Задача 3.1: Подсчет частоты элементов
# Посчитать сколько раз каждая буква встречается в строке (регистронезависимо)
text = "Hello World from Python Programming"
frequency = {}
for char in text.lower():
    if char.isalpha():  # Только буквы
        frequency[char] = frequency.get(char, 0) + 1

# Сортировка по убыванию частоты
sorted_freq = dict(sorted(frequency.items(), key=lambda x: x[1], reverse=True))
print("Частота букв:")
for letter, count in sorted_freq.items():
    print(f"  {letter}: {count}")

# Задача 3.2: Группировка данных по критерию
# Сгруппировать студентов по возрасту
students = [
    {"name": "Alice", "age": 20, "grade": "A"},
    {"name": "Bob", "age": 22, "grade": "B"},
    {"name": "Charlie", "age": 20, "grade": "A"},
    {"name": "David", "age": 21, "grade": "C"},
    {"name": "Eve", "age": 22, "grade": "B"}
]

students_by_age = {}
for student in students:
    age = student["age"]
    if age not in students_by_age:
        students_by_age[age] = []
    students_by_age[age].append(student["name"])

print("Студенты по возрастам:")
for age, names in students_by_age.items():
    print(f"  {age} лет: {', '.join(names)}")

# Задача 3.3: defaultdict для упрощения группировки
from collections import defaultdict

# Подсчет оценок по предметам
grades = [("math", "A"), ("physics", "B"), ("math", "A"),
          ("physics", "C"), ("chemistry", "B"), ("math", "B")]

grade_counts = defaultdict(lambda: defaultdict(int))
for subject, grade in grades:
    grade_counts[subject][grade] += 1

print("Статистика оценок по предметам:")
for subject, grades_dict in grade_counts.items():
    print(f"  {subject}: {dict(grades_dict)}")