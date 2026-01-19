def remove_dots_and_count():
    """Удаляет точки из строки и подсчитывает количество удалённых символов."""
    text = input("Введите строку: ")

    dot_count = text.count(".")
    result = text.replace(".", "")

    print(f"Результат: {result}")
    print(f"Удалено точек: {dot_count}")


if __name__ == "__main__":
    remove_dots_and_count()
