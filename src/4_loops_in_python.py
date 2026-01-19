def print_numbers_a_to_b():
    """Задание 1: Выводит все числа от A до B включительно (A ≤ B)."""
    a = int(input("Введите A: "))
    b = int(input("Введите B: "))

    for i in range(a, b + 1):
        print(i)


def print_numbers_ordered():
    """Задание 2: Выводит числа от A до B по возрастанию или убыванию."""
    a = int(input("Введите A: "))
    b = int(input("Введите B: "))

    if a < b:
        for i in range(a, b + 1):
            print(i)
    else:
        for i in range(a, b - 1, -1):
            print(i)


def print_odd_descending():
    """Задание 3: Выводит нечётные числа от A до B по убыванию (A > B)."""
    a = int(input("Введите A: "))
    b = int(input("Введите B: "))

    for i in range(a, b - 1, -1):
        if i % 2 != 0:
            print(i)


def sum_n_numbers():
    """Задание 4: Вычисляет сумму N введённых чисел."""
    n = int(input("Введите количество чисел N: "))
    total = 0

    for _ in range(n):
        total += int(input())

    print(f"Сумма: {total}")


def sum_of_cubes():
    """Задание 5: Вычисляет сумму 1³ + 2³ + 3³ + ... + n³."""
    n = int(input("Введите n: "))
    total = 0

    for i in range(1, n + 1):
        total += i ** 3

    print(f"Сумма кубов: {total}")


def factorial():
    """Задание 6: Вычисляет n! без использования math."""
    n = int(input("Введите n: "))
    result = 1

    for i in range(1, n + 1):
        result *= i

    print(f"{n}! = {result}")


def sum_of_factorials():
    """Задание 7: Вычисляет 1! + 2! + 3! + ... + n! одним циклом."""
    n = int(input("Введите n: "))
    factorial = 1
    total = 0

    for i in range(1, n + 1):
        factorial *= i
        total += factorial

    print(f"Сумма факториалов: {total}")


def print_staircase():
    """Задание 8: Выводит лесенку из n ступенек (n ≤ 9)."""
    n = int(input("Введите n (≤ 9): "))

    for i in range(1, n + 1):
        line = ""
        for j in range(1, i + 1):
            line += str(j)
        print(line)


def sum_fibonacci():
    """Задание 9: Вычисляет сумму первых N чисел Фибоначчи."""
    n = int(input("Введите N: "))

    if n <= 0:
        print("Сумма: 0")
        return

    a, b = 0, 1
    total = 0

    for _ in range(n):
        total += b
        a, b = b, a + b

    print(f"Сумма первых {n} чисел Фибоначчи: {total}")


def sum_fibonacci_from_k():
    """Задание 10: Вычисляет сумму N чисел Фибоначчи начиная с K-го (одним циклом)."""
    n = int(input("Введите N (количество): "))
    k = int(input("Введите K (начальная позиция): "))

    a, b = 0, 1
    total = 0
    count = 0

    for i in range(1, k + n):
        if i >= k:
            total += b
            count += 1
        a, b = b, a + b

    print(f"Сумма {n} чисел Фибоначчи с {k}-го: {total}")


if __name__ == "__main__":
    print("=== Практика: Циклы в Python ===")
    print("1. Числа от A до B")
    print("2. Числа от A до B (возрастание/убывание)")
    print("3. Нечётные числа убывания")
    print("4. Сумма N чисел")
    print("5. Сумма кубов")
    print("6. Факториал")
    print("7. Сумма факториалов")
    print("8. Лесенка")
    print("9. Сумма Фибоначчи")
    print("10. Сумма Фибоначчи с K-го")

    choice = input("\nВыберите номер задания: ")

    tasks = {
        "1": print_numbers_a_to_b,
        "2": print_numbers_ordered,
        "3": print_odd_descending,
        "4": sum_n_numbers,
        "5": sum_of_cubes,
        "6": factorial,
        "7": sum_of_factorials,
        "8": print_staircase,
        "9": sum_fibonacci,
        "10": sum_fibonacci_from_k,
    }

    if choice in tasks:
        tasks[choice]()
    else:
        print("Неверный номер задания")
