def sum_odd_indices():
    """Задание 1: Вычисляет сумму элементов с нечётными индексами в массиве."""
    n = int(input("Введите длину массива n: "))
    d = []

    for i in range(n):
        d.append(int(input(f"D[{i}] = ")))

    odd_sum = sum(d[i] for i in range(1, n, 2))

    print(f"Массив D: {d}")
    print(f"Сумма элементов с нечётными индексами: {odd_sum}")


def double_elements_less_than_15():
    """Задание 2: Заменяет элементы меньше 15 их удвоенными значениями."""
    arr = []

    for i in range(8):
        arr.append(int(input(f"Элемент[{i}] = ")))

    for i in range(len(arr)):
        if arr[i] < 15:
            arr[i] *= 2

    print(f"Преобразованный массив: {arr}")


if __name__ == "__main__":
    print("=== Практика: Операции над списками ===")
    print("1. Сумма элементов с нечётными индексами")
    print("2. Удвоение элементов < 15")

    choice = input("\nВыберите номер задания: ")

    tasks = {
        "1": sum_odd_indices,
        "2": double_elements_less_than_15,
    }

    if choice in tasks:
        tasks[choice]()
    else:
        print("Неверный номер задания")
