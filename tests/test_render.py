import unittest
from unittest import mock

from netrunner import render


class RenderTests(unittest.TestCase):
    def test_only_web_addresses_reach_the_browser(self):
        with mock.patch.object(render.subprocess, 'run') as run:
            for url in ('file:///etc/hosts', '--remote-debugging-port=1'):
                with self.assertRaises(ValueError):
                    render.render_pdf(url, 'x.pdf')
        run.assert_not_called()

    def test_a_browser_that_writes_nothing_is_an_error(self):
        with mock.patch.object(render, 'find_browser', return_value='browser'), \
             mock.patch.object(render.subprocess, 'run'):
            with self.assertRaises(OSError):
                render.render_pdf('https://a.test/', 'missing.pdf')


if __name__ == '__main__':
    unittest.main()
