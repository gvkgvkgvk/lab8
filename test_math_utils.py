import unittest
from math_utils import fact, fibonacci, gcd

class TestMathUtils(unittest.TestCase):
    def test_fact_valid(self):
        self.assertEqual(fact(0), 1)
        self.assertEqual(fact(1), 1)
        self.assertEqual(fact(5), 120)

    def test_fact_negative_raises(self):
        with self.assertRaises(ValueError):
            fact(-3)

    def test_fibonacci_valid(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(7), 13)

    def test_fibonacci_negative_raises(self):
        with self.assertRaises(ValueError):
            fibonacci(-1)
    
    def test_gcd_valid(self):
        self.assertEqual(gcd(48, 18), 6)
        self.assertEqual(gcd(-24, 36), 12)
        self.assertEqual(gcd(0, 5), 5)

    def test_gcd_invalid_type_raises(self):
        with self.assertRaises(TypeError):
            gcd(2.5, 4)

if __name__ == "__main__":
    unittest.main()
