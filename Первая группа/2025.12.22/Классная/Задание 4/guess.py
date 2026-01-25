
total_time = 240
left = 0
right = 0

k = 5
n = 10
mas = [5*(i+1) for i in range(n)]
print(mas)
print(sum(mas))

total_time -= k
count = 0
for i in range(n):
    if total_time - 5*(i+1) >= 0:
        total_time -= 5*(i+1)
        count = i+1
    else:
        break

print(count)

i = 5

res = 5 * i*(i+1)
