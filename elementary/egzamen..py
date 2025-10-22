import random


# studen = {
#     'lastname':'aikumush'
#     'firstname':'aikumush'
# }


# задача1
# max_a = 18
#
# group = {
#     f'учитель {i+1}': random.randint(10, 25)
#     for i in range(5)
# }
#
#
# result = {}
# for t, student in group.items():
#     if student> max_a:
#         print(f'{'учитель'}: исключено {student - max_a} ученик(ов)')
#     elif student < max_a:
#         print(f'{'читнль'}:набор открыт на (student - max_a')
#     else:
#         print(f'{'учитель'}: группа укомпликтивно')







# задача2
def find_keys():
    for froi in range(101):
        for cows in range(101 - froi):
            clais = 100 - froi - cows
            total_cost = 10000 * froi + 5000 * cows+1000 * clais
            if total_cost == 198000:
                print(froi,cows,clais)
                return
    print(0,0,0)

find_keys()







# задача3
def find_day(x,y):
    day = 1
    while x < y:
        x *= 1.1
        day += 10
    return day
v = float(input("введите пробег в первый день(X):"))
u = float(input("введите целовой пробег (Y):"))
print(f'на {find_day(v,u)}день (дня)спортсмен пробежит на менее{v}')










# задача4
while True:
    h = input("введите пароль")
    if len(h) < 8:
        print("очень крароткий")
        continue

    if "123"in h or "abs" in h:
        print("нельзя повторять")
        continue
    digit = False
    letter = False
    symbol = False

    i    = 0
    while i < len(h):
        f = h[i]
        if "0"<= f <= "9":
            digit = True
        elif ("a"<= f <= "z") or ("a" <= f <= "Z"):
            letter = True
        else:
            symbol = True
        i += 1
        continue
    if not digit:
        print("ошибка нет цифр!")
    elif not letter:
        print("ошибка нет буквы!")
    elif not symbol:
        print("ошибка нет символов!")
    else:
        print("пароль успешно установлено!")
        break





# задача5
kop = int(input("введите число"))
joi = int(input("введите число"))
sim = input('выберите одну из них |+|-|*|//|')
if sim == '+':
    print(kop + joi)
elif sim == '-':
    print(kop - joi)
elif sim == '*':
    print(kop * joi)
elif sim == '//':
    print(kop // joi)
else:
    print("мне всё равно")












# задача6
"""
str-принимает только букфы
int-принимает только четные число
float-принимает не четные число
boolean-True False
list - список
tuple - кортеж
dich - словарь ключ и значения
set - множество
"""

# задача7
keys = []
count = 0
while True:
    num = input("введите цифру:")
    keys.append(num)
    count += 1
    if num == '1':
        break

print(f'количевство попыток:{count}')
print(f'список попыток:',keys)



# задача8
my_list = [1,7,8,5,4,3,"aikumush","huawei"]
print(my_list)


my_tuple = (8,9,2,12,53)
print(my_tuple)


my_dich = {'name':'aikumush','age':17}
print(my_dich)


my_set = {1,1,1,2,7,8}
print(my_set)


# задача9
"""
cd
mkdir
touch
clear
rm - rf
pwd
cd..
ls-a
ls

"""




# задача10
for i in range(10):
    print(i)
else:
    print("цикл завершен ")


try:
    while True:
        print("uoi")
except KeyboardInterrupt:
    print("остановлена в ручную")
