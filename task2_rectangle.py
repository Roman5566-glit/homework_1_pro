# Создаём класс Rectangle (прямоугольник)
class Rectangle:
    """
    Класс, представляющий прямоугольник.
    """

    # Конструктор класса
    # Он вызывается при создании объекта
    def __init__(self, width: float, height: float):
        """
        Инициализирует объект прямоугольника.

        Параметры:
            width (float): Ширина прямоугольника.
            height (float): Высота прямоугольника.
        """
        # Сохраняем ширину и высоту в атрибутах объекта
        self.width = width
        self.height = height

    # Метод для вычисления площади
    def area(self) -> float:
        """Возвращает площадь прямоугольника."""
        return self.width * self.height

    # Метод для вычисления периметра
    def perimeter(self) -> float:
        """Возвращает периметр прямоугольника."""
        return 2 * (self.width + self.height)

    # Метод проверяет, является ли прямоугольник квадратом
    def is_square(self) -> bool:
        """Возвращает True, если прямоугольник квадрат."""
        # Если ширина равна высоте = это квадрат
        return self.width == self.height

    # Метод для изменения размеров прямоугольника
    def resize(self, new_width: float, new_height: float):
        """Изменяет ширину и высоту прямоугольника."""
        self.width = new_width
        self.height = new_height


if __name__ == "__main__":
    # Создаём объект класса Rectangle
    rect = Rectangle(5, 3)

    # Проверяем методы класса
    print("Area:", rect.area())
    print("Perimeter:", rect.perimeter())
    print("Is square:", rect.is_square())

# Меняем размеры прямоугольника
    rect.resize(4, 4)

    print("After resize:")
    print("Area:", rect.area())
    print("Is square:", rect.is_square())