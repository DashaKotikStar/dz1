# Задание 1: Произведение элементов списка
print("Задание 1: Произведение элементов списка")
user_list = list(map(int, input("Введите список целых чисел через пробел: ").split()))
result = 1
for num in user_list:
    result *= num
print(f"Произведение элементов списка: {result}")
print("--"*10, '\n')


# Задание 2: Минимум в списке (без min())
print("Задание 2: Минимум в списке")
user_list = list(map(int, input("Введите список целых чисел через пробел: ").split()))
minimum = user_list[0]
for num in user_list:
    if num < minimum:
        minimum = num
print(f"Минимальное значение в списке: {minimum}")
print("--"*10, '\n')


# Задание 3: Количество простых чисел в списке
print("Задание 3: Количество простых чисел в списке")
user_list = list(map(int, input("Введите список целых чисел через пробел: ").split()))

count = 0
for num in user_list:
    if num < 2:
        continue
    is_prime = True
    # Проверяем делители от 2 до корня из числа
    i = 2
    while i * i <= num:
        if num % i == 0:
            is_prime = False
            break
        i += 1
    if is_prime:
        count += 1

print(f"Количество простых чисел в списке: {count}")
print("--"*10, '\n')


# Задание 4: Удалить заданное число из списка и вернуть количество удалённых
print("Задание 4: Удаление числа из списка")
user_list = list(map(int, input("Введите список целых чисел через пробел: ").split()))
target = int(input("Введите число, которое нужно удалить: "))

count = 0
i = 0
while i < len(user_list):
    if user_list[i] == target:
        del user_list[i]
        count += 1
    else:
        i += 1

print(f"Удалено элементов: {count}")
print(f"Список после удаления: {user_list}")
print("--"*10, '\n')


# Задание 5: Объединить два списка
print("Задание 5: Объединение двух списков")
list1 = list(map(int, input("Введите первый список целых чисел через пробел: ").split()))
list2 = list(map(int, input("Введите второй список целых чисел через пробел: ").split()))

combined_list = list1 + list2

print(f"Объединенный список: {combined_list}")
print("--"*10, '\n')


# Задание 6: Возвести каждый элемент списка в заданную степень
print("Задание 6: Возведение элементов списка в степень")
user_list = list(map(int, input("Введите список целых чисел через пробел: ").split()))
exponent = int(input("Введите степень: "))

powered = []
for num in user_list:
    powered.append(num ** exponent)

print(f"Список после возведения в степень {exponent}: {powered}")
print("--"*10, '\n')