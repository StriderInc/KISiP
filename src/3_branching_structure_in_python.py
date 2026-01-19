import math


def filter_numbers_in_interval():
    """Задание 0: Выбирает из трёх чисел те, которые принадлежат интервалу [1,3]."""
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    c = int(input("Введите третье число: "))

    result = []
    if 1 <= a <= 3:
        result.append(a)
    if 1 <= b <= 3:
        result.append(b)
    if 1 <= c <= 3:
        result.append(c)

    if result:
        print(f"Числа в интервале [1,3]: {result}")
    else:
        print("Нет чисел в интервале [1,3]")


def find_max_of_two():
    """Задание 1: Сравнивает два числа и выводит наибольшее."""
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))

    if a > b:
        print(f"Наибольшее число: {a}")
    elif b > a:
        print(f"Наибольшее число: {b}")
    else:
        print("Числа равны")


def check_even_odd():
    """Задание 2: Проверяет, является ли число чётным или нечётным."""
    n = int(input("Введите число: "))

    if n % 2 == 0:
        print(f"{n} — чётное число")
    else:
        print(f"{n} — нечётное число")


def separate_digits():
    """Задание 3: Разделяет цифры числа на чётные и нечётные."""
    n = abs(int(input("Введите число: ")))

    even_digits = []
    odd_digits = []

    for digit in str(n):
        d = int(digit)
        if d % 2 == 0:
            even_digits.append(d)
        else:
            odd_digits.append(d)

    print(f"Чётные цифры: {even_digits}")
    print(f"Нечётные цифры: {odd_digits}")


def check_prime():
    """Задание 4: Проверяет, является ли число простым."""
    n = int(input("Введите число: "))

    if n < 2:
        print(f"{n} — не простое число")
        return

    is_prime = True
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{n} — простое число")
    else:
        print(f"{n} — составное число")


def calculate_average():
    """Задание 5: Вычисляет среднее арифметическое трёх чисел."""
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    c = float(input("Введите третье число: "))

    average = (a + b + c) / 3
    print(f"Среднее арифметическое: {average:.2f}")


def check_divisible_by_seven():
    """Задание 6: Проверяет, делится ли число на 7."""
    n = int(input("Введите число: "))

    if n % 7 == 0:
        print(f"{n} делится на 7")
    else:
        print(f"{n} не делится на 7")


def check_leap_year():
    """Задание 7: Определяет, является ли год високосным."""
    year = int(input("Введите год: "))

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} — високосный год")
    else:
        print(f"{year} — не високосный год")


def days_in_month():
    """Задание 8: Выводит количество дней в месяце по его номеру."""
    month = int(input("Введите номер месяца (1-12): "))

    if month in [1, 3, 5, 7, 8, 10, 12]:
        print("В этом месяце 31 день")
    elif month in [4, 6, 9, 11]:
        print("В этом месяце 30 дней")
    elif month == 2:
        print("В феврале 28 или 29 дней")
    else:
        print("Некорректный номер месяца")


def heron_formula():
    """Задание 9: Вычисляет площадь треугольника по формуле Герона."""
    a = float(input("Введите сторону a: "))
    b = float(input("Введите сторону b: "))
    c = float(input("Введите сторону c: "))

    if a + b > c and a + c > b and b + c > a:
        p = (a + b + c) / 2
        area = math.sqrt(p * (p - a) * (p - b) * (p - c))
        print(f"Площадь треугольника: {area:.2f}")
    else:
        print("Треугольник с такими сторонами не существует")


def check_three_equal():
    """Задание 10: Проверяет, равны ли три числа между собой."""
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    c = float(input("Введите третье число: "))

    if a == b == c:
        print("Все три числа равны")
    elif a == b or b == c or a == c:
        print("Два числа равны")
    else:
        print("Все числа разные")


def check_age():
    """Задание 11: Проверяет возраст и выводит соответствующее сообщение."""
    age = int(input("Введите ваш возраст: "))

    if age < 0:
        print("Некорректный возраст")
    elif age < 7:
        print("Вы дошкольник")
    elif age < 18:
        print("Вы школьник")
    elif age < 23:
        print("Вы студент")
    elif age < 60:
        print("Вы работающий взрослый")
    else:
        print("Вы на пенсии")


def check_positive_negative():
    """Задание 12: Определяет, является ли число положительным, отрицательным или нулём."""
    n = float(input("Введите число: "))

    if n > 0:
        print("Число положительное")
    elif n < 0:
        print("Число отрицательное")
    else:
        print("Число равно нулю")


def february_days():
    """Задание 13: Проверяет високосность года и выводит количество дней в феврале."""
    year = int(input("Введите год: "))

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"В феврале {year} года 29 дней (високосный)")
    else:
        print(f"В феврале {year} года 28 дней")


def point_in_square():
    """Задание 14: Проверяет, принадлежит ли точка квадрату (0,0)-(5,5)."""
    x = float(input("Введите координату x: "))
    y = float(input("Введите координату y: "))

    if 0 <= x <= 5 and 0 <= y <= 5:
        print(f"Точка ({x}, {y}) принадлежит квадрату")
    else:
        print(f"Точка ({x}, {y}) не принадлежит квадрату")


def sum_and_difference():
    """Задание 15: Вычисляет сумму и разность двух чисел."""
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))

    print(f"Сумма: {a + b}")
    print(f"Разность: {a - b}")


def check_divisible_by_three_and_five():
    """Задание 16: Проверяет кратность числа 3 и 5."""
    n = int(input("Введите число: "))

    if n % 3 == 0 and n % 5 == 0:
        print(f"{n} делится на 3 и на 5")
    elif n % 3 == 0:
        print(f"{n} делится только на 3")
    elif n % 5 == 0:
        print(f"{n} делится только на 5")
    else:
        print(f"{n} не делится ни на 3, ни на 5")


def check_century_year():
    """Задание 17: Определяет, является ли год вековым (делится на 100)."""
    year = int(input("Введите год: "))

    if year % 100 == 0:
        print(f"{year} — вековой год")
    else:
        print(f"{year} — не вековой год")


def check_integer_or_float():
    """Задание 18: Определяет, является ли введённое число целым или дробным."""
    n = float(input("Введите число: "))

    if n == int(n):
        print(f"{n} — целое число")
    else:
        print(f"{n} — дробное число")


if __name__ == "__main__":
    print("=== Практика: Ветвление в Python ===")
    print("0. Фильтр чисел в интервале [1,3]")
    print("1. Сравнение двух чисел")
    print("2. Проверка на чётность")
    print("3. Разделение цифр")
    print("4. Проверка на простоту")
    print("5. Среднее арифметическое")
    print("6. Кратность 7")
    print("7. Високосный год")
    print("8. Дни в месяце")
    print("9. Формула Герона")
    print("10. Равенство трёх чисел")
    print("11. Проверка возраста")
    print("12. Положительное/отрицательное")
    print("13. Дни в феврале")
    print("14. Точка в квадрате")
    print("15. Сумма и разность")
    print("16. Кратность 3 и 5")
    print("17. Вековой год")
    print("18. Целое или дробное")

    choice = input("\nВыберите номер задания: ")

    tasks = {
        "0": filter_numbers_in_interval,
        "1": find_max_of_two,
        "2": check_even_odd,
        "3": separate_digits,
        "4": check_prime,
        "5": calculate_average,
        "6": check_divisible_by_seven,
        "7": check_leap_year,
        "8": days_in_month,
        "9": heron_formula,
        "10": check_three_equal,
        "11": check_age,
        "12": check_positive_negative,
        "13": february_days,
        "14": point_in_square,
        "15": sum_and_difference,
        "16": check_divisible_by_three_and_five,
        "17": check_century_year,
        "18": check_integer_or_float,
    }

    if choice in tasks:
        tasks[choice]()
    else:
        print("Неверный номер задания")
