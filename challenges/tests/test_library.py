import unittest

from netrunner import library


class LibraryTests(unittest.TestCase):
    def test_video_id(self):
        for url in ('https://youtu.be/abc123?t=5', 'https://www.youtube.com/watch?list=x&v=abc123'):
            self.assertEqual(library.video_id(url), 'abc123', url)
        self.assertIsNone(library.video_id('https://youtube.com.evil.test/watch?v=abc123'))

    def test_nothing_is_counted_or_replaced_twice(self):
        index = {}
        self.assertTrue(library.add(index, 'a', 'First', 10))
        self.assertFalse(library.add(index, 'a', 'Other', 99))
        self.assertEqual(index['a']['title'], 'First')
        self.assertEqual(library.total_size(index), 10)


if __name__ == '__main__':
    unittest.main()
