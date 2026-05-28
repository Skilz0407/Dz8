# 1
while True:
    try:
        num = float(input("Введи число: "))
        print("Ты ввёл:", num)
        break
    except ValueError:
        print("Ошибка! Это не число, попробуй снова.")

# 2
while True:
    try:
        a = float(input("Число 1: "))
        b = float(input("Число 2: "))
        print("1:+  2:-  3:*  4:/")
        choice = input("Выбери операцию: ")
        if choice == "1":
            print("Ответ:", a + b)
        elif choice == "2":
            print("Ответ:", a - b)
        elif choice == "3":
            print("Ответ:", a * b)
        elif choice == "4":
            if b == 0:
                print("Ошибка! Деление на ноль")
            else:
                print("Ответ:", a / b)
        else:
            print("Неверный выбор")

        break
    except ValueError:
        print("Ошибка! Введи числа нормально.")

# 3
name = input("Имя: ")

while True:
    try:
        age = int(input("Возраст: "))
        if 1 <= age <= 120:
            print(f"{name}, тебе {age} лет")
            break
        else:
            print("Возраст должен быть от 1 до 120")
    except ValueError:
        print("Ошибка! Введи число.")

# 4
numbers = []

for i in range(5):
    while True:
        try:
            num = int(input(f"Число {i+1}: "))
            numbers.append(num)
            break
        except ValueError:
            print("Ошибка! Введи число.")
while True:
    try:
        index = int(input("Введи индекс (0-4): "))
        print("Элемент:", numbers[index])
        break
    except ValueError:
        print("Это не число!")
    except IndexError:
        print("Нет такого индекса!")

# 5
try:
    with open("file.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Файл не найден!")
except Exception as e:
    print("Другая ошибка:", e)

# 6
try:
    amount = float(input("Сумма в гривнах: "))
    rate = 0.027  
    usd = amount * rate
    print("В долларах:", usd)
except ValueError:
    print("Ошибка! Введи число.")

# 7
try:
    login = input("Логин: ")
    if len(login) < 3:
        raise ValueError("Логин слишком короткий")
    age = int(input("Возраст: "))
    if age < 1:
        raise ValueError("Возраст некорректный")
    password = input("Пароль: ")
    if len(password) < 5:
        raise ValueError("Пароль слишком короткий")
    print("Регистрация успешна!")
except ValueError as e:
    print("Ошибка:", e)
except Exception as e:
    print("Неизвестная ошибка:", e)