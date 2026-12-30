import unittest

from netrunner import stitch


class StitchTests(unittest.TestCase):
    def test_contents_then_notes_in_name_order(self):
        book = stitch.stitch({'2.md': '## Second\nb', '1.md': '# First\na', '3.md': ''})
        self.assertTrue(book.startswith('# Field notebook'))
        self.assertLess(book.index('- First'), book.index('- Second'))
        self.assertLess(book.index('- 3.md'), book.index('# First'))
        self.assertLess(book.index('# First'), book.index('## Second'))
        self.assertIn('\n---\n', book)


if __name__ == '__main__':
    unittest.main()
