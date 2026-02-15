import unittest
from fib import fibonacci

class TestFibonacci(unittest.TestCase):
    def test_fib_zero(self):
        self.assertEqual(fibonacci(0), 0)

    def test_fib_one(self):
        self.assertEqual(fibonacci(1), 1)

    def test_fib_two(self):
        self.assertEqual(fibonacci(2), 1)

    def test_fib_five(self):
        self.assertEqual(fibonacci(5), 5)

    def test_fib_ten(self):
        self.assertEqual(fibonacci(10), 55)

if __name__ == "__main__":
    unittest.main()
