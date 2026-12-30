import os
import tempfile
import unittest
from datetime import datetime, timezone

from netrunner import receipt


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = tmp.name
        self.path = os.path.join(self.folder, 'page.pdf')
        with open(self.path, 'wb') as f:
            f.write(b'abc')
        when = datetime(2027, 1, 2, 3, 4, tzinfo=timezone.utc)
        self.r = receipt.make_receipt('https://a.test/', self.path, when)

    def test_fields(self):
        self.assertEqual(self.r, {
            'url': 'https://a.test/',
            'file': 'page.pdf',
            'saved_at': '2027-01-02T03:04:00+00:00',
            'sha256': 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad',
        })

    def test_unchanged_file_passes(self):
        self.assertTrue(receipt.check_receipt(self.r, self.folder))

    def test_changed_file_fails(self):
        with open(self.path, 'ab') as f:
            f.write(b'!')
        self.assertFalse(receipt.check_receipt(self.r, self.folder))

    def test_missing_file_fails(self):
        os.remove(self.path)
        self.assertFalse(receipt.check_receipt(self.r, self.folder))


if __name__ == '__main__':
    unittest.main()
