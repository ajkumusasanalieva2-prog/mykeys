
while True:
    v = input("Введите пароль: ")

    if len(v) < 8:
        print("Короткий!")
        continue

    if "123" in v or "abs" in v:
        print("Нельзя повторять!")
        continue

    digit = False
    letter = False
    symbol = False

    i = 0
    while i < len(v):
        c = v[i]
        if "0" <= c <= "9":
            digit = True
        elif ("a" <= c <= "z") or ("A" <= c <= "Z"):
            letter = True
        else:
            symbol = True
        i += 1

    if not digit:
        print("Ошибка: нет цифр!")
    elif not letter:
        print("Ошибка: нет букв!")
    elif not symbol:
        print("Ошибка: нет символов!")
    else:
        print("Надежный пароль")
        break