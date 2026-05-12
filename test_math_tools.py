import unittest
from math_tools import square, cube, add


class TestMathTools(unittest.TestCase):

    def test_square(self):
        self.assertEqual(square(4), 16)

    def test_cube(self):
        self.assertEqual(cube(3), 27)

    def test_add(self):
        self.assertEqual(add(10, 5), 15)


if __name__ == "__main__":
    unittest.main()