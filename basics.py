"""Общие задания лабораторной работы №1."""

import re
from math import hypot


def evaluate_formula(x):
    return hypot(x, 1) / (1 + abs(x))


def harmonic_series(size):
    return (1 / index for index in range(1, size + 1))


def sorted_numbers(numbers):
    return sorted(numbers)


def cumulative_sums(numbers):
    total = 0
    for number in numbers:
        total += number
        yield number, total


def transform_text(text, variant, word=""):
    words = re.findall(r"[^\W\d_]+", text, flags=re.UNICODE)
    if variant == 1:
        return sum(item.lower().startswith("е") for item in words)
    if variant == 2:
        return text.replace(":", "%"), text.count(":")
    if variant == 3:
        return text.replace(".", ""), text.count(".")
    if variant == 4:
        return text.replace("а", "о"), text.count("а"), len(text)
    if variant == 5:
        return text.lower()
    if variant == 6:
        return text.replace("а", ""), text.count("а")
    if variant == 7:
        middle = len(text) // 2
        return text[:middle].replace("п", "*") + text[middle:]
    if variant == 8:
        return len(words)
    if variant == 9:
        return sum(item.casefold() == word.casefold() for item in words)
    if variant == 10:
        return re.sub(r"\b[a-zA-Z]", lambda match: match[0].upper(), text)
    if variant == 11:
        longest = max(map(len, re.findall(r"н+", text.lower())), default=0)
        return longest, text.replace("!", ".")
    if variant == 12:
        return [item for item in words if item.lower().endswith("я")]
    raise ValueError("Номер варианта должен быть от 1 до 12")


def main():
    x = float(input("Введите x для вычисления формулы: "))
    print(f"f(x) = {evaluate_formula(x):.6f}")
    size = int(input("Сколько чисел ввести? "))
    if size < 0:
        raise ValueError("Количество чисел должно быть неотрицательным")
    numbers = [float(input(f"Число {index + 1}: ")) for index in range(size)]
    print("По возрастанию:", sorted_numbers(numbers))
    terms = int(input("Сколько членов гармонического ряда вывести? "))
    if terms < 0:
        raise ValueError("Количество членов ряда должно быть неотрицательным")
    for index, (term, total) in enumerate(cumulative_sums(harmonic_series(terms)), 1):
        print(f"{index}: член ряда {term:.6f}, накопленная сумма {total:.6f}")
    text = input("Введите русскоязычный текст: ")
    print("Слов на букву е:", transform_text(text, 1))


if __name__ == "__main__":
    main()
