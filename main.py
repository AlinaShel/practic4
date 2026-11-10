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
        ch = input("Выберите пункт: ").strip
        if ch == "1":
            return create_manual(rows, cols)
        elif ch == "2":
            return create_auto(rows, cols)
        elif ch == "3":
            return old
        else:
            print("Нет такого пункта")


def print_matrix(m):
    print(m)


def func_a(m):
    idx = np.argwhere(m < 0)
    if len(idx) == 0:
        print("Отрицательных элементов нет")
    for i, j in idx:
        print("Элемент", m[i, j], "- индексы [" + str(i) + "][" + str(j) + "]")


def func_b(m):
    idx = np.argwhere(m % 5 == 0)
    if len(idx) == 0:
        print("Элементов, кратных 5, нет")
    for i, j in idx:
        print("Элемент", m[i, j], "- индексы [" + str(i) + "][" + str(j) + "]")


def func_c(m):
    upper = np.triu(m, k=1)
    count = np.sum(upper > 0)
    print("Положительных элементов выше главной диагонали:", count)


def func_d(m):
    m2 = m.copy()
    m2[:, [0, -1]] = m2[:, [-1, 0]]
    return m2


def func_e(m):
    mask = np.all(m != 0, axis=1)
    if not mask.any():
        print("Нет строк без нулей")
        return
    good = m[mask]
    print("Сумма положительных элементов:", int(good[good > 0].sum()))


def functions_menu(m):
    while True:
        print()
        print("--- Функции ---")
        print("а. Индексы отрицательных элементов")
        print("б. Элементы, кратные 5, и их индексы")
        print("в. Количество положительных элементов выше главной диагонали")
        print("г. Поменять местами первый и последний столбец")
        print("д. Сумма положительных элементов в строках без нулей")
        print("е. Назад")
        ch = input("Выберите пункт (буква или цифра 1-6): ")
        if ch == "а" or ch == "1":
            func_a(m)
        elif ch == "б" or ch == "2":
            func_b(m)
        elif ch == "в" or ch == "3":
            func_c(m)
        elif ch == "г" or ch == "4":
            func_d(m)
        elif ch == "д" or ch == "5":
            func_e(m)
        elif ch == "е" or ch == "6":
            return
        else:
            print("Нет такого пункта")


def main():
    rows = 0
    cols = 0
    matrix = None

    while True:
        show_menu()
        choice = input("Выберите пункт: ").strip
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
            if matrix is None:
                print("Массив ещё не создан (пункт 2)")
            else:
                print_matrix(matrix)
        elif choice == "4":
            if matrix is None:
                print("Массив ещё не создан (пункт 2)")
            else:
                functions_menu(matrix)
        elif choice == "5":
            print("Программа завершена")
            break
        else:
            print("Нет такого пункта, попробуйте ещё раз")


main()
