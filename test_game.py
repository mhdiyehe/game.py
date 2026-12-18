import unittest
import random

class TestNumberGame(unittest.TestCase):

    def test_random_number_is_in_range(self):
        number = random.randint(1, 20)
        self.assertGreaterEqual(number, 1)
        self.assertLessEqual(number, 20)

    def test_guess_comparison(self):
        number = 10
        guess = 5
        self.assertLess(guess, number)

    def test_correct_guess(self):
        number = 10
        guess = 10
        self.assertEqual(guess, number)

if __name__ == "__main__":
    unittest.main()