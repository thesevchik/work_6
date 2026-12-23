import numpy as np


def change_nums(working_massive):
    working_massive[working_massive < 10] = 42
    print("Результат замены элементов < 10 на 42:\n", working_massive)

def find_negatives(working_massive):
    neg_indices = np.argwhere(working_massive < 0)
    if len(neg_indices) == 0:
        print("Отрицательных элементов нет.")
    else:
        print("Индексы отрицательных элементов [строка, столбец]:")
        for idx in neg_indices:
            print(f"[{idx[0]}][{idx[1]}]")

def find_sums_rows_and_cols(working_massive):
    print("Суммы по строкам:", np.sum(working_massive, axis=1))
    print("Суммы по столбцам:", np.sum(working_massive, axis=0))

def get_diagonals(working_massive):
    print("Главная диагональ:", np.diagonal(working_massive))
    print("Побочная диагональ:", np.diagonal(np.fliplr(working_massive)))

def find_column_with_max_element(working_massive):
    col_sums = np.sum(working_massive, axis=0)
    max_col = np.argmax(col_sums)
    print(f"Столбец с макс. суммой: Индекс {max_col} (Сумма: {col_sums[max_col]})")