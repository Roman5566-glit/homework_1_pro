# Импортируем модуль math, чтобы использовать число π (pi)
import math


# Функция для вычисления площади круга
def calculate_circle_area(radius: float) -> float:
    """
    Вычисляет площадь круга по радиусу.

    Параметры:
        radius (float): Радиус круга.

    Возвращает:
        float: Площадь круга.
    """
    # Формула площади круга: π * r²
    return math.pi * radius ** 2


# Просим пользователя ввести радиус круга
radius = float(input("Enter radius: "))

# Вызываем функцию и сохраняем результат
area = calculate_circle_area(radius)

# Выводим площадь круга
print("Circle area:", area)