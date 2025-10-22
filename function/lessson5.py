"""
# lambda - лямда - анонимная функция
# """
from sys import excepthook


# j = input("напиши что нибудь")
# try:
#     l = int(j)
# except ValueError:
#     print("произашло ошибка попробуйту сначала ")


# fruits = ["apple","banaba","cherry"]
# j = int(input("asdfg"))
# try:
#     print(fruits[j])
# except IndexError:
#     print("такого индекса не существует")
#


# def info_user(**klon):
#     try:
#         name = klon['name']
#         age = klon['age']
#         return f'привет {name} тебе {age} лет'
#     except KeyError:
#         return "не хватает данных"
#
# print(info_user(name = 'aikumush', age=17))




def calculator():
    while True:
        try:
            num = int(input("ввуедите число"))
            num1 = int(input("введите число"))
            sim = input('+| - | * | / ')

            if sim == '+':
                print(num + num1)
            elif sim == '-':
                if num1 > num:
                    print('зачем мне отрицательное число')
                    continue
                print(num - num1)
            elif sim == '*':
                print(num * num1)
            elif sim == '/':
                if num1 == 0:
                    print('не определеног')
                    continue
                print(num/num1)
            else:
                print('непровильно выбранны данные')
                continue
        except ValueError:
            print('нужно ввести только цифры')
            continue
        else:
            break

calculator()


# joi = lambda x: x * 7
# print(joi (5))
#
# n = lambda x: x % 8 == 0
# print(n (7))