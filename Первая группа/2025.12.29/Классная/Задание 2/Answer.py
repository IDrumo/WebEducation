k = int(input())
beautiful_numbers = []

# Генерируем числа до 10^7 (этого хватит для k=10000)
for num in range(19, 10 ** 7):  # 19 - первое прекрасное число
    if sum(map(int, str(num))) == 10:
        beautiful_numbers.append(num)
        if len(beautiful_numbers) == k:
            print(num)
            exit()
