import math


def calculate_hypotenuse(a: float, b: float) -> float:
    """Вычисляет длину гипотенузы по двум катетам."""
    return math.sqrt(a ** 2 + b ** 2)


def compare_hypotenuses():
    """Задание 1: Сравнивает гипотенузы двух прямоугольных треугольников."""
    print("Первый треугольник:")
    a1 = float(input("Катет a1: "))
    b1 = float(input("Катет b1: "))

    print("Второй треугольник:")
    a2 = float(input("Катет a2: "))
    b2 = float(input("Катет b2: "))

    h1 = calculate_hypotenuse(a1, b1)
    h2 = calculate_hypotenuse(a2, b2)

    print(f"\nГипотенуза 1: {h1:.2f}")
    print(f"Гипотенуза 2: {h2:.2f}")

    if h1 > h2:
        print(f"Гипотенуза 1 ({h1:.2f}) больше, чем гипотенуза 2 ({h2:.2f})")
    elif h2 > h1:
        print(f"Гипотенуза 2 ({h2:.2f}) больше, чем гипотенуза 1 ({h1:.2f})")
    else:
        print("Гипотенузы равны")


def sort_word_letters(word: str) -> str:
    """Сортирует буквы в слове по алфавиту."""
    return "".join(sorted(word))


def sort_letters_in_words():
    """Задание 2: Сортирует буквы каждого слова в строке по алфавиту."""
    text = input("Введите строку: ")

    words = text.split()
    sorted_words = [sort_word_letters(word) for word in words]
    result = " ".join(sorted_words)

    print(f"Результат: {result}")


if __name__ == "__main__":
    print("=== Практика: Функции и процедуры ===")
    print("1. Сравнение гипотенуз")
    print("2. Сортировка букв в словах")

    choice = input("\nВыберите номер задания: ")

    tasks = {
        "1": compare_hypotenuses,
        "2": sort_letters_in_words,
    }

    if choice in tasks:
        tasks[choice]()
    else:
        print("Неверный номер задания")
