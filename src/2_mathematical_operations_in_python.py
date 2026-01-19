import math


def calculate_expression():
    """Вычисляет арифметическое выражение Z = (9πt + 10cos(x)) / (√t - |sin(t)|) * e^x."""
    x = int(input("Введите переменную x: "))
    t = int(input("Введите переменную t: "))

    numerator = 9 * math.pi * t + 10 * math.cos(x)
    denominator = math.sqrt(t) - math.fabs(math.sin(t))
    z = (numerator / denominator) * math.pow(math.e, x)

    print("z = {0:.2f}".format(z))


if __name__ == "__main__":
    calculate_expression()
