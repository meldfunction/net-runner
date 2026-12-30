import unittest

from netrunner import aliases


class AliasTests(unittest.TestCase):
    def test_one_alias_per_service(self):
        book = {}
        first = aliases.alias_for('shop', book, 'me.test', lambda words: words[0])
        self.assertTrue(first.endswith('@me.test'))
        self.assertEqual(aliases.alias_for('shop', book, 'me.test', lambda words: words[-1]), first)

    def test_services_never_share(self):
        book, picks = {}, iter([0, 0, 0, 0, 1, 1])
        choose = lambda words: words[next(picks)]
        a = aliases.alias_for('shop', book, 'me.test', choose)
        b = aliases.alias_for('bank', book, 'me.test', choose)
        self.assertNotEqual(a, b)

    def test_who_leaked(self):
        book = {'shop': 'amber-anvil@me.test'}
        self.assertEqual(aliases.who_leaked('Amber-Anvil@me.test', book), 'shop')
        self.assertIsNone(aliases.who_leaked('x@me.test', book))


if __name__ == '__main__':
    unittest.main()
