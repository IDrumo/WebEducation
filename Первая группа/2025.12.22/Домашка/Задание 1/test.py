import time
from Answer import linear_solution, binary_search_solution


def test_performance():
    n_values = [10**1, 10**2, 10**3, 10**4, 10**5]
    time_values = [i*60 for i in n_values]

    for i in range(len(n_values)):
        n = n_values[i]
        t = time_values[i]
        k = 20  # Неважно для демонстрации

        # Простое решение
        start = time.time()
        for _ in range(10000):  # Многократное выполнение для точности
            linear_solution(n, k, t)
        simple_time = time.time() - start

        # Бинарный поиск
        start = time.time()
        for _ in range(10000):  # Многократное выполнение для точности
            binary_search_solution(n, k, t)
        binary_time = time.time() - start

        print(f"n={n:7}: Линейный: {simple_time:.6f}с, Бинарный: {binary_time:.6f}с")


test_performance()