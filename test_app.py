import unittest

from app import word_count


class TestWordCount(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(word_count("software is a team sport"), 6)

    def test_empty_string(self):
        self.assertEqual(word_count(""), 0)

    def test_extra_spaces(self):
        self.assertEqual(word_count("  too   many    spaces "), 3)


if __name__ == "__main__":
    unittest.main()
