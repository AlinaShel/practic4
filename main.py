import numpy as np


def show_menu():
    print()
    print("===== ГЛАВНОЕ МЕНЮ =====")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


def read_int(text):
    while True:
        s = input(text)
        try:
            return int(s)
        except ValueError:
            print("Ошибка: нужно ввести целое число")


def input_size():
    while True:
        r = read_int("Количество строк (высота): ")
        c = read_int("Количество столбцов (ширина): ")
        if r > 0 and c > 0:
            return r, c
        print("Ошибка: размеры должны быть больше нуля")


def create_manual(rows, cols):
    m = np.zeros((rows, cols), dtype=int)
    for i in range(rows):
        for j in range(cols):
            m[i, j] = read_int("Элемент [" + str(i) + "][" + str(j) + "]: ")
    return m


def create_auto(rows, cols):
    return np.random.randint(0, 101, size=(rows, cols))


def create_menu(rows, cols, old):
    while True:
        print()
        print("--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        ch = input("Выберите пункт: ")
        if ch == "1":
            return create_manual(rows, cols)
        elif ch == "2":
            return create_auto(rows, cols)
        elif ch == "3":
            return old
        else:
            print("Нет такого пункта")

def main():
    rows = 0
    cols = 0
    matrix = None

    while True:
        show_menu()
        choice = input("Выберите пункт: ")
        if choice == "1":
            rows, cols = input_size()
            matrix = None
            print("Размер задан:", rows, "x", cols)
        elif choice == "2":
            if rows == 0:
                print("Сначала задайте размер массива (пункт 1)")
            else:
                matrix = create_menu(rows, cols, matrix)
        elif choice == "3":
            print("Пункт 3 пока не готов")
        elif choice == "4":
            print("Пункт 4 пока не готов")
        elif choice == "5":
            print("Программа завершена")
            break
        else:
            print("Нет такого пункта, попробуйте ещё раз")


main()
