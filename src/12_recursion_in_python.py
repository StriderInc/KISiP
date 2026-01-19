def reverse_number(n: int) -> None:
    """Задание А3: Выводит цифры числа в обратном порядке (рекурсивно)."""
    if n < 10:
        print(n, end="")
        return

    print(n % 10, end="")
    reverse_number(n // 10)


def print_odd_positions() -> None:
    """Задание Б3: Выводит 1-й, 3-й, 5-й... элементы последовательности.
    
    Функция без параметров и глобальных переменных.
    Считывает числа с клавиатуры до 0.
    """
    try:
        n = int(input())
    except ValueError:
        return

    if n == 0:
        return

    print(n)

    try:
        next_n = int(input())
    except ValueError:
        return

    if next_n == 0:
        return

    print_odd_positions()


if __name__ == "__main__":
    print("=== Практика: Рекурсия ===")
    print("1. Вывод числа в обратном порядке")
    print("2. Вывод 1-го, 3-го, 5-го... элементов")

    choice = input("\nВыберите номер задания: ")

    if choice == "1":
        num = int(input("Введите число: "))
        print("Результат: ", end="")
        reverse_number(abs(num))
        print()
    elif choice == "2":
        print("Введите числа (0 для завершения):")
        print_odd_positions()
    else:
        print("Неверный номер задания")
