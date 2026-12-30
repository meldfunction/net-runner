import unittest

from netrunner import witness

RECEIPT = {'url': 'https://a.test/', 'file': 'page.pdf', 'saved_at': '2027-01-02', 'sha256': 'abc'}


class WitnessTests(unittest.TestCase):
    def test_an_unchanged_receipt_agrees(self):
        note = witness.witness(RECEIPT, 'Sam')
        self.assertEqual(note['witness'], 'Sam')
        self.assertTrue(witness.agrees(dict(reversed(list(RECEIPT.items()))), note))

    def test_any_edit_is_noticed(self):
        note = witness.witness(RECEIPT, 'Sam')
        self.assertFalse(witness.agrees(dict(RECEIPT, saved_at='2027-01-01'), note))


if __name__ == '__main__':
    unittest.main()
