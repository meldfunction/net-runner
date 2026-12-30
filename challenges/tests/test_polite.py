import unittest

from netrunner import polite

SITE = {
    'https://a.test/': ['https://a.test/one', 'https://other.test/x', 'https://a.test/two'],
    'https://a.test/one': ['https://a.test/', 'https://a.test/two'],
    'https://a.test/two': ['https://a.test/three'],
    'https://a.test/three': [],
}


class SameSiteTests(unittest.TestCase):
    def test_same_host(self):
        self.assertTrue(polite.same_site('https://a.test/', 'https://a.test/page'))

    def test_other_hosts_and_schemes_are_refused(self):
        for link in ('https://other.test/', 'https://a.test.evil.test/', 'file:///etc/hosts'):
            self.assertFalse(polite.same_site('https://a.test/', link), link)


class RobotsTests(unittest.TestCase):
    def test_disallowed_path(self):
        rules = 'User-agent: *\nDisallow: /private/\n'
        self.assertFalse(polite.allowed(rules, 'https://a.test/private/x'))
        self.assertTrue(polite.allowed(rules, 'https://a.test/public'))


class CrawlTests(unittest.TestCase):
    def test_visits_each_page_once_and_stays_on_site(self):
        self.assertEqual(polite.crawl('https://a.test/', SITE.__getitem__), list(SITE))

    def test_stops_at_the_limit(self):
        self.assertEqual(len(polite.crawl('https://a.test/', SITE.__getitem__, max_pages=2)), 2)

    def test_pauses_between_requests(self):
        pauses = []
        polite.crawl('https://a.test/', SITE.__getitem__, pause=lambda: pauses.append(1))
        self.assertEqual(len(pauses), len(SITE) - 1)


if __name__ == '__main__':
    unittest.main()
