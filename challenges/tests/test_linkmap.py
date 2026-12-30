import unittest

from netrunner import linkmap

ONE = '<link rel="canonical" href="https://www.a.test/s"><a href="/me">x</a><a href="https://b.test/1">y</a><a href="mailto:x@y.z">m</a>'
TWO = '<base href="https://a.test/"><a href="https://b.test/2">y</a><a href="https://c.test/">z</a>'


class LinkMapTests(unittest.TestCase):
    def test_links_in_one_page(self):
        home, links = linkmap.links_in(ONE)
        self.assertEqual(home, 'https://www.a.test/s')
        self.assertEqual(links, ['https://www.a.test/me', 'https://b.test/1'])

    def test_edges_carry_a_count_and_a_reason(self):
        edges, skipped = linkmap.link_map({'two.html': TWO, 'one.html': ONE, 'x.html': '<a href="/q">q</a>'})
        self.assertEqual(edges, [
            {'a': 'a.test', 'b': 'b.test', 'n': 2, 'why': ['one.html', 'two.html']},
            {'a': 'a.test', 'b': 'c.test', 'n': 1, 'why': ['two.html']}])
        self.assertEqual(skipped, ['x.html'])


if __name__ == '__main__':
    unittest.main()
