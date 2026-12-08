"""Домашние упражнения 3.3.1–3.3.5 лабораторной работы № 1."""

from math import cos, exp, pi, sin, sqrt


def homework_formula(x, t):
    denominator = sqrt(t) - abs(sin(t))
    if denominator == 0:
        raise ValueError("Знаменатель равен нулю")
    return (9 * pi * t + 10 * cos(x)) / denominator * exp(x)


def main():
    name = input("Ваши фамилия, имя, отчество? ")
    age = int(input("Сколько Вам лет? "))
    city = input("Где вы живёте? ")
    print(f"Ваше имя: {name}")
    print(f"Ваш возраст: {age}")
    print(f"Вы живёте в {city}")

    x = float(input("Введите x: "))
    t = float(input("Введите t: "))
    print(f"Z = {homework_formula(x, t):.2f}")

    numbers = [int(input(f"Целое число {index}: ")) for index in range(1, 4)]
    print("Числа из [1, 3]:", [number for number in numbers if 1 <= number <= 3])

    price = float(input("Цена 1 кг конфет: "))
    for weight in range(1, 11):
        print(f"{weight} кг: {price * weight:.2f}")

    total = count = 0
    number = int(input("Член последовательности (0 завершает ввод): "))
    while number != 0:
        total += number
        count += 1
        number = int(input("Следующий член: "))
    print(f"Сумма: {total}. Число членов до завершающего нуля: {count}.")

    text = input("Строка для проверки: ")
    print("Палиндром" if text == text[::-1] else "Строка не является палиндромом")


if __name__ == "__main__":
    main()
