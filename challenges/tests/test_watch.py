import unittest

from netrunner import watch

FEED = """<rss version="2.0"><channel><title>T</title>
<item><title>Road closed</title><link>https://a.test/1</link></item>
<item><title>Vote moved</title><link>https://a.test/2</link></item>
</channel></rss>"""


class WatchTests(unittest.TestCase):
    def test_read_feed(self):
        self.assertEqual(watch.read_feed(FEED),
                         {'https://a.test/1': 'Road closed', 'https://a.test/2': 'Vote moved'})

    def test_hostile_titles_stay_in_the_folder(self):
        self.assertEqual(watch.safe_name('../../etc/passwd'), 'etc_passwd')
        self.assertEqual(watch.safe_name('///'), 'untitled')
        self.assertEqual(len(watch.safe_name('a' * 500)), 80)

    def test_changes(self):
        self.assertEqual(watch.changes({'a': 'x', 'b': 'y'}, {'b': 'z', 'c': 'w'}),
                         {'new': ['c'], 'changed': ['b'], 'gone': ['a']})


if __name__ == '__main__':
    unittest.main()
