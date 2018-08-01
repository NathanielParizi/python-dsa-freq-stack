import unittest

from solution import FreqStack


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        stack = FreqStack()
        for n in [5, 7, 5, 7, 4, 5]:
            stack.push(n)
        self.assertEqual([stack.pop() for _ in range(4)], [5, 7, 5, 4])

    def test_case_2(self):
        with self.assertRaises(IndexError):
            FreqStack().pop()


if __name__ == "__main__":
    unittest.main()
