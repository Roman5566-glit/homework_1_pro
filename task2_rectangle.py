class Rectangle:
    """
    Класс, представляющий прямоугольник.
    """

    def __init__(self, width: float, height: float):
        """
        Инициализирует объект прямоугольника.

        Параметры:
            width (float): Ширина прямоугольника.
            height (float): Высота прямоугольника.
        """
        self.width = width
        self.height = height

    def area(self) -> float:
        """Возвращает площадь прямоугольника."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Возвращает периметр прямоугольника."""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """Возвращает True, если прямоугольник квадрат."""
        return self.width == self.height

    def resize(self, new_width: float, new_height: float):
        """Изменяет ширину и высоту прямоугольника."""
        self.width = new_width
        self.height = new_height


if __name__ == "__main__":
    rect = Rectangle(5, 3)

    print("Area:", rect.area())
    print("Perimeter:", rect.perimeter())
    print("Is square:", rect.is_square())

    rect.resize(4, 4)

    print("After resize:")
    print("Area:", rect.area())
    print("Is square:", rect.is_square())
