import unittest

from text_cleaner import clean_text


class CleanTextTests(unittest.TestCase):
    def test_collapses_spaces(self):
        self.assertEqual(clean_text("hello    world"), "hello world")

    def test_normalizes_line_endings(self):
        self.assertEqual(clean_text("one\r\ntwo"), "one\ntwo")

    def test_collapses_many_blank_lines(self):
        self.assertEqual(clean_text("one\n\n\n\ntwo"), "one\n\ntwo")

    def test_trims_outer_whitespace(self):
        self.assertEqual(clean_text("  hello world  \n"), "hello world")


if __name__ == "__main__":
    unittest.main()
