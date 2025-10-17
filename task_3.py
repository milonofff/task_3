import unittest
import math


# Базовый класс для всех фигур
class Shape:
    def area(self):
        raise NotImplementedError("This method should be overridden by subclasses")


# Класс для круга
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        # Площадь круга = π * r^2
        return math.pi * self.radius ** 2


# Класс для треугольника
class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        # Проверка на существование треугольника через неравенство треугольников
        if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
            raise ValueError("These sides do not form a valid triangle")

        # Площадь треугольника по формуле Герона
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def is_right_triangle(self):
        # Проверка, является ли треугольник прямоугольным (по теореме Пифагора)
        sides = sorted([self.a, self.b, self.c])
        return math.isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2)


# Тесты
class TestShapeArea(unittest.TestCase):

    # Проверка площади круга
    def test_circle_area(self):
        # Тест для круга с радиусом 5
        circle = Circle(5)
        # Ожидаемая площадь круга = π * 5^2 = 78.54
        self.assertAlmostEqual(circle.area(), 78.54, places=2)

    # Проверка площади треугольника
    def test_triangle_area(self):
        # Треугольник со сторонами 3, 4, 5 (прямоугольный треугольник)
        triangle = Triangle(3, 4, 5)
        # Площадь треугольника = 1/2 * основание * высота = 1/2 * 3 * 4 = 6
        self.assertEqual(triangle.area(), 6.0)

    # Проверка на прямоугольность треугольника
    def test_right_triangle(self):
        # Прямоугольный треугольник 3, 4, 5
        triangle = Triangle(3, 4, 5)
        # Треугольник с такими сторонами должен быть прямоугольным
        self.assertTrue(triangle.is_right_triangle())

    # Проверка на не прямоугольный треугольник
    def test_non_right_triangle(self):
        # Треугольник 5, 5, 8 (не прямоугольный)
        triangle = Triangle(5, 5, 8)
        # Этот треугольник не прямоугольный
        self.assertFalse(triangle.is_right_triangle())

    # Проверка на невалидные данные для треугольника
    def test_invalid_triangle(self):
        # Треугольник с длинами сторон, которые не могут составить треугольник
        # Сумма двух меньших сторон 1 + 1 = 2, но третья сторона 100 (не образует треугольник)
        with self.assertRaises(ValueError):
            triangle = Triangle(1, 1, 100)
            triangle.area()


if __name__ == '__main__':
    unittest.main()
