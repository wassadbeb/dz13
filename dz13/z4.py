
numbers = [-5, 3, -2, 8, -1, 4, -7, 6]


result_list_comprehension = sum([x ** 2 for x in numbers if x > 0])
print("Генератор списка:", result_list_comprehension)


result_map_filter = sum(map(lambda x: x ** 2, filter(lambda x: x > 0, numbers)))
print("map и filter:", result_map_filter)


sum_squares = 0
for x in numbers:
    if x > 0:
        sum_squares += x ** 2
result_loop = sum_squares
print("Цикл for:", result_loop)


