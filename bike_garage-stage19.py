# === Stage 19: Скользящее среднее ===
# Project: BikeGarage
from collections import deque


def moving_average(values, window):
    """Вычисляет скользящее среднее по числовому показателю.

    values: итерируемый объект с числовыми значениями, связанными с «велосипед».
    window: размер скользящего окна (число последних значений, участвующих в расчёте).
    Возвращает список средних значений, вычисленных для каждого окна.
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным числом")

    window_values = deque(maxlen=window)
    result = []

    for value in values:
        window_values.append(value)
        result.append(sum(window_values) / len(window_values))

    return result


if __name__ == "__main__":
    пробеги = [100, 250, 400, 600, 900, 1300, 1800]
    средние = moving_average(пробеги, 3)
    print("Пробег:", пробеги)
    print("Скользящее среднее (окно 3):", средние)
