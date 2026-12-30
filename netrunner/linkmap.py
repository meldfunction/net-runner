"""Who links to whom, worked out from saved web pages. See challenges/05."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit


class _Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = self.base = None
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        href = attrs.get('href')
        if not href:
            return
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = href
        elif tag == 'base':
            self.base = href
        elif tag == 'a':
            self.hrefs.append(href)


def _web(url):
    return urlsplit(url).scheme in ('http', 'https')


def _site(url):
    return urlsplit(url).netloc.lower().removeprefix('www.')


def links_in(html):
    """Return (home, links) for one saved page."""
    page = _Page()
    page.feed(html)
    home = next((u for u in (page.canonical, page.base) if u and _web(u)), None)
    links = [urljoin(home, h) if home else h for h in page.hrefs]
    return home, [u for u in links if _web(u)]


def link_map(pages):
    """Take a dict of {file name: html} and return (edges, skipped)."""
    found, skipped = {}, []
    for name in sorted(pages):
        home, links = links_in(pages[name])
        if not home:
            skipped.append(name)
            continue
        for link in links:
            a, b = _site(home), _site(link)
            if a != b:
                edge = found.setdefault((a, b), {'a': a, 'b': b, 'n': 0, 'why': []})
                edge['n'] += 1
                if name not in edge['why']:
                    edge['why'].append(name)
    return sorted(found.values(), key=lambda e: (-e['n'], e['a'], e['b'])), skipped


if __name__ == '__main__':
    import pathlib
    import sys
    if len(sys.argv) != 2:
        sys.exit('usage: python3 -m netrunner.linkmap FOLDER_OF_SAVED_PAGES')
    edges, skipped = link_map({p.name: p.read_text(encoding='utf-8', errors='replace')
                               for p in pathlib.Path(sys.argv[1]).glob('*.html')})
    for e in edges:
        print(f"{e['a']} links to {e['b']}, {e['n']} times ({', '.join(e['why'])})")
    if skipped:
        print('Could not tell where these came from: ' + ', '.join(skipped))
