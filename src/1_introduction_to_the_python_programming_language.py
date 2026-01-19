def collect_and_display_user_info():
    """Запрашивает ФИО, возраст и место жительства, затем выводит их."""
    full_name = input("Ваши фамилия, имя? ")
    age = input("Сколько Вам лет? ")
    location = input("Где вы живете? ")

    print(f"Ваши фамилия, имя: {full_name}")
    print(f"Ваш возраст: {age}")
    print(f"Вы живете в: {location}")


if __name__ == "__main__":
    collect_and_display_user_info()
