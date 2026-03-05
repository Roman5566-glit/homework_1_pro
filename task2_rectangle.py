# Создаём класс Rectangle (прямоугольник)
class Rectangle:

    # Конструктор класса
    # Он вызывается при создании объекта

    def __init__(self, width, height):
        # Сохраняем ширину и высоту в атрибутах объекта

        self.width = width
        self.height = height

    # Метод для вычисления площади

    def area(self):
        return self.width * self.height

    # Метод для вычисления периметра

    def perimeter(self):
        return 2 * (self.width + self.height)

    # Метод проверяет, является ли прямоугольник квадратом

    def is_square(self):
        # Если ширина равна высоте = это квадрат

        return self.width == self.height

    # Метод для изменения размеров прямоугольника

    def resize(self, new_width, new_height):
        self.width = new_width
        self.height = new_height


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