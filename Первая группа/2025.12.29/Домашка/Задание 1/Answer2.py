def solve_two_pointers():
    t = int(input())

    for _ in range(t):
        x = int(input())
        found = False

        # Создаем список всех возможных кубов
        max_val = int(x ** (1 / 3)) + 1
        cubes = [i * i * i for i in range(1, max_val + 1)]

        # Используем два указателя
        left, right = 0, len(cubes) - 1

        while left <= right:
            current_sum = cubes[left] + cubes[right]

            if current_sum == x:
                found = True
                break
            elif current_sum < x:
                left += 1
            else:
                right -= 1

        print("YES" if found else "NO")