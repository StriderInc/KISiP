INPUT_FILE = "FIO_gruppa_vvod.txt"
OUTPUT_FILE = "FIO_gruppa_vivod.txt"


def read_matrix_from_file(filename: str) -> tuple:
    """Читает матрицу из файла. Первая строка: n m, далее — элементы матрицы."""
    with open(filename, "r", encoding="utf-8") as f:
        first_line = f.readline().strip().split()
        n, m = int(first_line[0]), int(first_line[1]) if len(first_line) > 1 else int(first_line[0])

        matrix = []
        for _ in range(n):
            row = list(map(float, f.readline().strip().split()))
            matrix.append(row)

    return matrix, n, m


def write_to_file(filename: str, content: str):
    """Записывает строку в файл."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)


def matrix_to_string(matrix: list) -> str:
    """Преобразует матрицу в строку для вывода."""
    lines = []
    for row in matrix:
        lines.append(" ".join(f"{x:8.2f}" for x in row))
    return "\n".join(lines)


def check_symmetric_file():
    """Задание 1: Проверяет симметричность матрицы (ввод/вывод из файлов)."""
    matrix, n, _ = read_matrix_from_file(INPUT_FILE)

    result = []
    result.append("Матрица:")
    result.append(matrix_to_string(matrix))

    is_symmetric = True
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                is_symmetric = False
                break
        if not is_symmetric:
            break

    if is_symmetric:
        result.append("\nМатрица симметрична относительно главной диагонали")
    else:
        result.append("\nМатрица НЕ симметрична")

    output = "\n".join(result)
    write_to_file(OUTPUT_FILE, output)
    print(f"Результат записан в {OUTPUT_FILE}")


def move_max_to_corner_file():
    """Задание 2: Перемещает максимум в угол (ввод/вывод из файлов)."""
    matrix, n, m = read_matrix_from_file(INPUT_FILE)

    result = []
    result.append("Исходная матрица:")
    result.append(matrix_to_string(matrix))

    max_val = matrix[0][0]
    max_i, max_j = 0, 0

    for i in range(n):
        for j in range(m):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_i, max_j = i, j

    result.append(f"\nМаксимальный элемент: {max_val} в позиции [{max_i}][{max_j}]")

    if max_i != 0:
        matrix[0], matrix[max_i] = matrix[max_i], matrix[0]

    if max_j != 0:
        for row in matrix:
            row[0], row[max_j] = row[max_j], row[0]

    result.append("\nПреобразованная матрица:")
    result.append(matrix_to_string(matrix))

    output = "\n".join(result)
    write_to_file(OUTPUT_FILE, output)
    print(f"Результат записан в {OUTPUT_FILE}")


if __name__ == "__main__":
    print("=== Практика: Работа с файлами ===")
    print(f"Входной файл: {INPUT_FILE}")
    print(f"Выходной файл: {OUTPUT_FILE}")
    print()
    print("1. Проверка симметричности матрицы")
    print("2. Перемещение максимума в угол")

    choice = input("\nВыберите номер задания: ")

    tasks = {
        "1": check_symmetric_file,
        "2": move_max_to_corner_file,
    }

    if choice in tasks:
        tasks[choice]()
    else:
        print("Неверный номер задания")
