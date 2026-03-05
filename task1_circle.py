import math


def calculate_circle_area(radius: float) -> float:
    """
    Вычисляет площадь круга по радиусу.

    Параметры:
        radius (float): Радиус круга.

    Возвращает:
        float: Площадь круга.
    """
    return math.pi * radius ** 2


radius = float(input("Enter radius: "))

print("Circle area:", calculate_circle_area(radius))
