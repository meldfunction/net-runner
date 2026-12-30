import unittest

from netrunner import tabs


class TabTests(unittest.TestCase):
    def test_copies_of_a_page_count_once(self):
        text = 'News https://A.test/x?utm_source=z&id=1#top\nhttps://a.test/x?id=1\nnot a tab'
        self.assertEqual(tabs.read_tabs(text), [('News', 'https://a.test/x?id=1')])

    def test_bookmark_exports_and_other_schemes(self):
        html = '<DT><A HREF="https://a.test/">A</A><DT><A HREF="javascript:alert(1)">bad</A>'
        self.assertEqual(tabs.read_tabs(html), [('A', 'https://a.test/')])

    def test_worksheet_puts_the_busiest_site_first(self):
        sheet = tabs.worksheet([('b', 'https://b.test/'), ('a1', 'https://a.test/1'),
                                ('a[2]', 'https://a.test/2')])
        self.assertLess(sheet.index('## a.test (2)'), sheet.index('## b.test (1)'))
        self.assertIn('[a(2)](<https://a.test/2>)', sheet)


if __name__ == '__main__':
    unittest.main()
