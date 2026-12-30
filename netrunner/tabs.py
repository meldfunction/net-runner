"""Too many tabs? Turn a list of them into a short worksheet of decisions.

python3 -m netrunner.tabs tabs.txt > worksheet.md

Give it one address per line (a title may come first), or a bookmarks file
exported from your browser. Everything stays on your machine.
"""
import re
import sys
from html.parser import HTMLParser
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TRACKING = ('utm_', 'fbclid', 'gclid', 'mc_cid', 'mc_eid')


class _Bookmarks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tabs, self._url, self._text = [], None, []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self._url, self._text = dict(attrs).get('href'), []

    def handle_data(self, data):
        if self._url:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == 'a' and self._url:
            self.tabs.append((''.join(self._text).strip(), self._url))
            self._url = None


def clean(url):
    """Drop tracking tags and the #fragment so copies of one page match."""
    parts = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if not k.lower().startswith(TRACKING)]
    return urlunsplit((parts.scheme, parts.netloc.lower(), parts.path, urlencode(query), ''))


def read_tabs(text):
    """Return a list of (title, url) without repeats."""
    if re.search(r'<a\s', text, re.I):
        parser = _Bookmarks()
        parser.feed(text)
        found = parser.tabs
    else:
        found = []
        for line in text.splitlines():
            match = re.search(r'https?://\S+', line)
            if match:
                found.append((line[:match.start()].strip(' \t-|'), match.group()))
    tabs = {}
    for title, url in found:
        if urlsplit(url).scheme in ('http', 'https'):
            url = clean(url)
            tabs[url] = tabs.get(url) or title
    return [(title or url, url) for url, title in tabs.items()]


def worksheet(tabs):
    """Group tabs by site, busiest first, with a decision to make for each."""
    sites = {}
    for title, url in tabs:
        sites.setdefault(urlsplit(url).netloc.removeprefix('www.'), []).append((title, url))
    lines = [f'# {len(tabs)} tabs across {len(sites)} sites', '',
             'Before you sort, finish this sentence: **I opened these because I was trying to ...**', '',
             'Give each tab one mark. **D** means do something with it this week, **K** means keep a copy,',
             '**R** means read it (three at most) and **C** means close it.', '']
    for site, items in sorted(sites.items(), key=lambda s: (-len(s[1]), s[0])):
        lines += [f'## {site} ({len(items)})', '']
        for title, url in items:
            safe = title.replace('[', '(').replace(']', ')')
            lines.append(f'- [ ] D K R C: [{safe}](<{url}>)')
        lines.append('')
    lines += ['## What did you learn?', '',
              'Write two sentences here. Anything still unmarked after a week was probably a C.', '']
    return '\n'.join(lines)


def main(argv):
    if len(argv) != 2:
        sys.exit('usage: python3 -m netrunner.tabs TABS_FILE')
    with open(argv[1], encoding='utf-8', errors='replace') as f:
        tabs = read_tabs(f.read())
    print(worksheet(tabs) if tabs else 'No web addresses found in that file.')


if __name__ == '__main__':
    main(sys.argv)
