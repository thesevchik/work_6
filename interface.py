import numpy as np

def main_menu():
    print("\n=== МЕНЮ ===")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")
    return input("Выберите пункт меню: ")

def sub_menu_create():
    print("\n=== Создание массива ===")
    print("1. Вручную")
    print("2. Автоматически (случайные числа 0-100)")
    print("3. Назад")
    return input("Выберите спосо: ")

def sub_menu_functions(massive):
    if massive is None:
        print("ОШИБКА: Массива нет.")
        return

    working_massive = massive.copy() # Работаем с копией

    while True:
        print("\n--- Выполнение функций ---")
        print("а) Заменить все элементы меньше 10 числом 42")
        print("б) Напечатать индексы отрицательных элементов")
        print("в) Вычислить сумму элементов каждого столбца и строки")
        print("г) Напечатать главную и побочную диагонали")
        print("д) Найти столбец с наибольшей суммой элементов")
        print("0) Назад")

        choice = input("Выберите подпункт (а-д) или '0' для выхода: ").strip().lower()

        if choice in ['а', 'a']:
            working_massive[working_massive < 10] = 42
            print("Результат замены элементов < 10 на 42:\n", working_massive)
        elif choice in ['б', 'b']:
            neg_indices = np.argwhere(working_massive < 0)
            if len(neg_indices) == 0:
                print("Отрицательных элементов нет.")
            else:
                print("Индексы отрицательных элементов [строка, столбец]:")
                for idx in neg_indices:
                    print(f"[{idx[0]}][{idx[1]}]")
        elif choice in ['в', 'v']:
            print("Суммы по строкам:", np.sum(working_massive, axis=1))
            print("Суммы по столбцам:", np.sum(working_massive, axis=0))
        elif choice in ['г', 'g']:
            print("Главная диагональ:", np.diagonal(working_massive))
            print("Побочная диагональ:", np.diagonal(np.fliplr(working_massive)))
        elif choice in ['д', 'd']:
            col_sums = np.sum(working_massive, axis=0)
            max_col = np.argmax(col_sums)
            print(f"Столбец с макс. суммой: Индекс {max_col} (Сумма: {col_sums[max_col]})")
        elif choice == '3':
            break

def run_program():
    rows, cols = 0, 0
    massive = None

    while True:
        choice = main_menu()

        if choice == '1':
            try:
                rows = int(input("Введите количество строк (высоту): "))
                cols = int(input("Введите количество столбцов (ширину): "))
                if rows <= 0 or cols <= 0:
                    print("Размеры должны быть больше 0.")
                    rows, cols = 0, 0
                else:
                    print(f"Размер установлен: {rows}x{cols}")
            except ValueError:
                print("ОШИБКА: требуются целые числа.")

        elif choice == '2':
            if rows == 0 or cols == 0:
                print("Сначала задайте размер массива в пункте 1.")
                continue
            while True:
                sub_choice = sub_menu_create()
                if sub_choice == '1':
                    massive = np.zeros((rows, cols), dtype=int)
                    print("Ввод элементов вручную: ")
                    for i in range(rows):
                        for j in range(cols):
                            while True:
                                try:
                                    massive[i][j] = int(input(f"Введите элемент под индексом [{i}][{j}]: "))
                                    break
                                except ValueError:
                                    print("Введите целое число.")
                    print("Массив успешно заполнен вручную.")
                    break
                elif sub_choice == '2':
                    massive = np.random.randint(0, 101, size=(rows, cols))
                    print("Массив заполнен случайными числами от 0 до 100.")
                    break
                elif sub_choice == '3':
                    break

        elif choice == '3':
            if massive is None:
                print("Массив еще не создан.")
            else:
                print("\nТекущий массив:\n", massive)
                print(f"Размерность массива: {massive.shape[0]} строк(и) "
                      f"на {massive.shape[1]} столбец(ца/цов)")

        elif choice == '4':
            sub_menu_functions(massive)

        if choice == '5':
            print("Работа программы завершена.")
            break