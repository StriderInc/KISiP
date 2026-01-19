def input_matrix(n: int, m: int) -> list:
    """Вводит матрицу n x m с клавиатуры."""
    matrix = []
    for i in range(n):
        row = []
        for j in range(m):
            row.append(float(input(f"[{i}][{j}] = ")))
        matrix.append(row)
    return matrix


def print_matrix(matrix: list):
    """Выводит матрицу на экран."""
    for row in matrix:
        print(" ".join(f"{x:8.2f}" for x in row))


def check_symmetric():
    """Задание 1: Проверяет, является ли квадратная матрица симметричной относительно главной диагонали."""
    n = int(input("Введите размер матрицы n: "))
    matrix = input_matrix(n, n)

    print("\nМатрица:")
    print_matrix(matrix)

    is_symmetric = True
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                is_symmetric = False
                break
        if not is_symmetric:
            break

    if is_symmetric:
        print("\nМатрица симметрична относительно главной диагонали")
    else:
        print("\nМатрица НЕ симметрична")


def move_max_to_corner():
    """Задание 2: Перемещает максимальный элемент матрицы в верхний левый угол."""
    n = int(input("Введите количество строк n: "))
    m = int(input("Введите количество столбцов m: "))
    matrix = input_matrix(n, m)

    print("\nИсходная матрица:")
    print_matrix(matrix)

    max_val = matrix[0][0]
    max_i, max_j = 0, 0

    for i in range(n):
        for j in range(m):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_i, max_j = i, j

    print(f"\nМаксимальный элемент: {max_val} в позиции [{max_i}][{max_j}]")

    if max_i != 0:
        matrix[0], matrix[max_i] = matrix[max_i], matrix[0]

    if max_j != 0:
        for row in matrix:
            row[0], row[max_j] = row[max_j], row[0]

    print("\nПреобразованная матрица:")
    print_matrix(matrix)


if __name__ == "__main__":
    print("=== Практика: Двумерные массивы ===")
    print("1. Проверка симметричности матрицы")
    print("2. Перемещение максимума в угол")

    choice = input("\nВыберите номер задания: ")

    tasks = {
        "1": check_symmetric,
        "2": move_max_to_corner,
    }

    if choice in tasks:
        tasks[choice]()
    else:
        print("Неверный номер задания")
