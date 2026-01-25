def solve_optimal():
    t = int(input())

    for _ in range(t):
        x = int(input())
        found = False

        # Используем два указателя
        a = 1
        b = int(x ** (1 / 3)) + 1

        while a <= b:
            current_sum = a * a * a + b * b * b

            if current_sum == x:
                found = True
                break
            elif current_sum < x:
                a += 1
            else:
                b -= 1

        print("YES" if found else "NO")