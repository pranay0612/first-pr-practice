import unittest

from word_counter import count_words


class TestCountWords(unittest.TestCase):
    def test_counts_simple_sentence(self):
        self.assertEqual(count_words("hello world"), 2)

    def test_ignores_extra_whitespace(self):
        self.assertEqual(count_words("  hello   world  "), 2)

    def test_single_word(self):
        self.assertEqual(count_words("hello"), 1)


if __name__ == "__main__":
    unittest.main()
