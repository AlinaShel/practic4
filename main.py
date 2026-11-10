"""Практическая работа №4"""
import numpy as np


def show_menu():
    """Печатает главное меню программы."""
    print()
    print("===== МЕНЮ ПРОГРАММЫ =====")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


def read_int(text):
    """Запрашивает у пользователя целое число,
    пока не будет введено корректно."""
    while True:
        s = input(text)
        try:
            return int(s)
        except ValueError:
            print("Ошибка: нужно ввести целое число")


def input_size():
    """Запрашивает у пользователя размеры массива (строки и столбцы)."""
    while True:
        r = read_int("Количество строк (высота): ")
        c = read_int("Количество столбцов (ширина): ")
        if r > 0 and c > 0:
            return r, c
        print("Ошибка: размеры должны быть больше нуля")


def create_manual(rows, cols):
    """Создаёт массив заданного размера, заполняя его вручную с клавиатуры."""
    m = np.zeros((rows, cols), dtype=int)
    for i in range(rows):
        for j in range(cols):
            m[i, j] = read_int("Элемент [" + str(i) + "][" + str(j) + "]: ")
    return m


def create_auto(rows, cols):
    """Создаёт массив заданного размера со случайными целыми числами
    от 0 до 100."""
    return np.random.randint(0, 101, size=(rows, cols))


def create_menu(rows, cols, old):
    """Меню создания массива: вручную, автоматически или отмена."""
    while True:
        print()
        print("--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        ch = input("Выберите пункт: ").strip()
        if ch == "1":
            return create_manual(rows, cols)
        elif ch == "2":
            return create_auto(rows, cols)
        elif ch == "3":
            return old
        else:
            print("Нет такого пункта")


def print_matrix(m):
    """Печатает массив в консоль."""
    print(m)


def func_a(m):
    """Пункт «а»: находит и печатает индексы всех отрицательных элементов."""
    idx = np.argwhere(m < 0)
    if len(idx) == 0:
        print("Отрицательных элементов нет")
    for i, j in idx:
        print("Элемент", m[i, j], "- индексы [" + str(i) + "][" + str(j) + "]")


def func_b(m):
    """Пункт «б»: находит и печатает все элементы, кратные 5, и их индексы."""
    idx = np.argwhere(m % 5 == 0)
    if len(idx) == 0:
        print("Элементов, кратных 5, нет")
    for i, j in idx:
        print("Элемент", m[i, j], "- индексы [" + str(i) + "][" + str(j) + "]")


def func_c(m):
    """Пункт «в»: считает количество положительных элементов
    выше главной диагонали."""
    upper = np.triu(m, k=1)
    count = np.sum(upper > 0)
    print("Положительных элементов выше главной диагонали:", count)


def func_d(m):
    """Пункт «г»: меняет местами первый и последний столбцы массива."""
    m[:, [0, -1]] = m[:, [-1, 0]]
    print("Массив после перестановки столбцов:")
    print_matrix(m)


def func_e(m):
    """Пункт «д»: сумма положительных элементов в строках без нулей."""
    mask = np.all(m != 0, axis=1)
    if not mask.any():
        print("Нет строк без нулей")
        return
    good = m[mask]
    print("Сумма положительных элементов:", int(good[good > 0].sum()))


def functions_menu(m):
    """Меню выбора одной из функций а–д для работы с массивом."""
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
    """Запускает главный цикл программы и хранит её состояние."""
    rows = 0
    cols = 0
    matrix = None

    while True:
        show_menu()
        choice = input("Выберите пункт: ").strip()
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
