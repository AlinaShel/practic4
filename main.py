def show_menu():
    print()
    print("===== ГЛАВНОЕ МЕНЮ =====")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


rows = 0
cols = 0
matrix = []

while True:
    show_menu()
    choice = input("Выберите пункт: ")
    if choice == "1":
        print("Пункт 1 пока не готов")
    elif choice == "2":
        print("Пункт 2 пока не готов")
    elif choice == "3":
        print("Пункт 3 пока не готов")
    elif choice == "4":
        print("Пункт 4 пока не готов")
    elif choice == "5":
        print("Программа завершена")
        break
    else:
        print("Нет такого пункта, попробуйте ещё раз")
