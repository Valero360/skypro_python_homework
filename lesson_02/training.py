# Работа со списками
import math
employee_list = ["John Snow", "Piter Pen",
                 "Drakula", "IvanIV", "Moana", "Juilet"]
print(employee_list[1] + ", " + employee_list[-2])

# Деление на 3


def dev_by_three(num):
    if num % 3 == 0:
        return "Да"
    else:
        return "Нет"


number = 13
result = dev_by_three(number)
print(f"Делится ли на три {number}? - {result}")

# Округление


def min_boxes(items):
    return math.ceil(items / 5)


print(min_boxes(6))
print(min_boxes(10))
print(min_boxes(167))

# Два делителя


def check_divisibility(n):
    for i in range(1, n + 1):
        if i % 2 == 0 and i % 4 == 0:
            print(f"{i} - Делится и на 2, и на 4")
        elif i % 2 == 0:
            print(f"{i} - Делится на 2, но не на 4")
        else:
            print(i)


check_divisibility(8)


# Квартал
def quarter_of_year(month):
    if 1 <= month <= 3:
        return "I квартал"
    elif 4 <= month <= 6:
        return "II квартал"
    elif 7 <= month <= 9:
        return "III квартал"
    elif 10 <= month <= 12:
        return "IV квартал"
    else:
        return "Неверный месяц"


print(quarter_of_year(5))


# Фильтрация списка
my_list = [17, 34, 9, 21, 13, 48, 24, 7, 81, 29, 16, 12, 42]
for x in my_list:
    if x > 15 and x % 3 == 0:
        print(x)


# Range
result = list(range(25, 0, -5))
print(result)


# Поменять значения местами
var_1 = 50
var_2 = 5
var_1, var_2 = var_2, var_1
print(var_1, var_2)
