numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = list(map(lambda x: x ** 2, numbers))
print("Квадраты чисел:", squares)


odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print("Нечетные числа:", odd_numbers)

cratno_3 = list(filter(lambda x: x % 3 == 0, numbers))
print("Числа, кратные 3:", cratno_3)


strings = list(map(lambda x: str(x), numbers))
print("Числа как строки:", strings)

cubes_chent = list(map(lambda x: x ** 3, filter(lambda x: x % 2 == 0, numbers)))
print("Кубы четных чисел:", cubes_chent)