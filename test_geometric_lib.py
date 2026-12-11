import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertAlmostEqual(circle.area(5), 78.53981633974483)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), 19.634954084936208)

    def test_area_large(self):
        self.assertAlmostEqual(circle.area(10000), 314159265.3589793, places=6)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_invalid_type(self):
        with self.assertRaises(TypeError):
            circle.area("5")

    def test_perimeter_positive(self):
        self.assertAlmostEqual(circle.perimeter(5), 31.41592653589793)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_float(self):
        self.assertAlmostEqual(circle.perimeter(1.5), 9.42477796076938)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)


class RectangleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(rectangle.area(4, 5), 20)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_square(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_float(self):
        self.assertAlmostEqual(rectangle.area(2.5, 4.0), 10.0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-4, 5)

    def test_area_string_input(self):
        with self.assertRaises(TypeError):
            rectangle.area("4", 5)

    def test_perimeter_positive(self):
        self.assertEqual(rectangle.perimeter(4, 5), 18)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_float(self):
        self.assertAlmostEqual(rectangle.perimeter(1.5, 2.5), 8.0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-4, 5)


class SquareTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(square.area(4), 16)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_area_large(self):
        self.assertEqual(square.area(10000), 100000000)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-4)

    def test_perimeter_positive(self):
        self.assertEqual(square.perimeter(4), 16)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_float(self):
        self.assertAlmostEqual(square.perimeter(2.5), 10.0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-4)

    def test_perimeter_string_input(self):
        with self.assertRaises(TypeError):
            square.perimeter("4")


class TriangleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(triangle.area(4, 5), 10.0)

    def test_area_zero(self):
        self.assertEqual(triangle.area(0, 5), 0.0)

    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(3.5, 2.0), 3.5)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-4, 5)

    def test_perimeter_positive(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(1.5, 2.5, 3.5), 7.5)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_invalid_triangle(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)

    def test_perimeter_string_input(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("3", "4", "5")


if __name__ == "__main__":
    unittest.main()
