
total_time = 240
left = 0
right = 0

k = 5
n = 10
mas = [1*(i+1) for i in range(n)]
for i, value in enumerate(mas):
    print(f"Индекс: {i}, Элемент: {value}")

# Цикл от 1 до n
# на каждой итерации вычитать
# проверка на истраченость времени

i = 4
print(mas[i]*(mas[i]+1)//2)
# total_time = 5 * mid * (mid + 1) // 2