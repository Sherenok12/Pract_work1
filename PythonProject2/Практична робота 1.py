import math
def main_menu():
    while True:
        print("\n*   Калькулятор площі поверхні тіл   *")
        print("1. Теоретичний матеріал")
        print("2. Обчислення площі поверхні")
        print("3. Інформація про автора")
        print("4. Вихід")

        choice = input("Виберіть пункт меню (1-4): ")

        if choice == "1":
            show_theory()
        elif choice == "2":
            calculate_menu()
        elif choice == "3":
            show_author()
        elif choice == "4":
            print("Програму завершено.")
            break
        else:
            print("Невірний вибір!")

def show_theory():
    while True:
        print("\n*   Теоретичний матеріал   *")
        print("1.Визначення")
        print("2.Формули")
        print("3.Назад")

        choice = input("Виберіть пункт (1-3): ")

        if choice == "1":
            print("\nВизначення:")
            print("Куб — правильний багатогранник, що має 6 квадратних граней.")
            print("Циліндр — тіло, утворене обертанням прямокутника навколо однієї зі сторін.")
            print("Сфера — тіло, всі точки поверхні якого рівновіддалені від центра.")
            input("\nНатисніть Enter для повернення...")
        elif choice == "2":
            print("\n📐 Формули площі поверхні:")
            print("1. Куб: S = 6 * a^2")
            print("2. Циліндр: S = 2πr^2 + 2πrh")
            print("3. Сфера: S = 4πr^2")
            input("\nНатисніть Enter для повернення...")
        elif choice == "3":
            break
        else:
            print("Невірний вибір")


def calculate_menu():
    while True:
        print("\n*  Обчислення площі поверхні  *")
        print("1.Куб")
        print("2.Циліндр")
        print("3.Сфера")
        print("4.Повернутися назад")

        choice = input("Виберіть фігуру (1-4): ")

        if choice == "1":
            calc_cube()
        elif choice == "2":
            calc_cylinder()
        elif choice == "3":
            calc_sphere()
        elif choice == "4":
            break
        else:
            print("Невірний вибір")

def calc_cube():
    try:
        a = float(input("Введіть довжину ребра куба a: "))
        if a <= 0:
            print("Довжина не бути меньше 0!")
            return
        s = 6 * (a ** 2)
        print(f"Площа куба = {s:.4f}")
    except ValueError:
        print("Введіть числове значення!")

def calc_cylinder():
    try:
        r = float(input("Введіть радіус основи r: "))
        h = float(input("Введіть висоту h: "))
        if r <= 0 or h <= 0:
            print("Радіус і висота не можуть бути меньше 0!")
            return
        s = 2 * math.pi * (r ** 2) + 2 * math.pi * r * h
        print(f"Площа циліндра = {s:.4f}")
    except ValueError:
        print("Введіть числові значення!")

def calc_sphere():
    try:
        r = float(input("Введіть радіус сфери: "))
        if r <= 0:
            print("Радіус не може бути меньше 0")
            return
        s = 4 * math.pi * (r ** 2)
        print(f"Площа сфери = {s:.4f}")
    except ValueError:
        print("Введіть числові значення!")

def show_author():
    print("\n *  Інформація про автора  *")
    print("Програму виконав: Шеренок Олександр")
    print("Група: ПД-22")
    input("\nНатисніть Enter для повернення в меню")

main_menu()
