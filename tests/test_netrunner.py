import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cli
import pdf_downloader


def response(content_type, text='', body=b''):
    r = mock.Mock(headers={'Content-Type': content_type}, text=text)
    r.iter_content.return_value = [body]
    return r


class SaveTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = pdf_downloader.PDFDownloader(log_file=os.path.join(self.tmp.name, 'log'))

    def fake_convert(self, url, path, options):
        with open(path, 'wb') as f:
            f.write(b'%PDF')

    def test_web_pages_and_pdfs_are_both_saved(self):
        replies = {'https://a.test/page': response('text/html', '<title>Hi</title>'),
                   'https://a.test/x.pdf': response('application/pdf', body=b'%PDF')}
        with mock.patch.object(pdf_downloader.requests, 'get', lambda url, **kw: replies[url]), \
             mock.patch.object(pdf_downloader.pdfkit, 'from_url', self.fake_convert):
            self.d.download_pdfs(set(replies), self.tmp.name)
        self.assertEqual((self.d.successful_downloads, self.d.failed_downloads), (2, 0))

    def test_same_title_does_not_overwrite(self):
        with mock.patch.object(pdf_downloader.requests, 'get',
                               lambda url, **kw: response('text/html', '<title>Same</title>')), \
             mock.patch.object(pdf_downloader.pdfkit, 'from_url', self.fake_convert):
            paths = {self.d.save(u, self.tmp.name) for u in ('https://a.test/1', 'https://a.test/2')}
        self.assertEqual(len(paths), 2)

    def test_local_file_urls_are_refused(self):
        self.assertIsNone(self.d.save('file:///etc/hosts', self.tmp.name))


class CrawlTests(unittest.TestCase):
    def test_crawl_returns_saved_urls(self):
        with mock.patch.object(cli, 'download_or_convert_to_pdf', return_value='x.pdf'), \
             mock.patch.object(cli, 'fetch_content', return_value='<a href="/b">b</a>'):
            saved = cli.process_url('https://a.test/', '.', 1)
        self.assertEqual(saved, {'https://a.test/', 'https://a.test/b'})


class ImportTests(unittest.TestCase):
    def test_menu_function_is_imported(self):
        self.assertTrue(callable(cli.extract_urls_and_base_from_html))


if __name__ == '__main__':
    unittest.main()
