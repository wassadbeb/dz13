from functools import reduce


numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print("Произведение чисел:", product)  


minimum = reduce(lambda x, y: x if x < y else y, numbers)
print("Минимальное число:", minimum)  


strings = ["Hello", " ", "World", "!"]
combined = reduce(lambda x, y: x + y, strings)
print("Объединенная строка:", combined) 


n = 5
factorial = reduce(lambda x, y: x * y, range(1, n + 1))
print(f"Факториал {n} =", factorial)  
 