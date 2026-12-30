"""Know what you have already saved, so nothing is fetched or lost twice. See challenges/10."""
from urllib.parse import parse_qs, urlsplit


def video_id(url):
    """Return the id from a youtu.be or youtube.com/watch address, or None."""
    parts = urlsplit(url)
    host = parts.netloc.lower().removeprefix('www.')
    if host == 'youtu.be':
        return parts.path.strip('/') or None
    if host == 'youtube.com' and parts.path == '/watch':
        return parse_qs(parts.query).get('v', [None])[0]
    return None


def add(index, ident, title, size):
    """Record an item in index. Return True if it was new."""
    if ident in index:
        return False
    index[ident] = {'title': title, 'size': size}
    return True


def total_size(index):
    """Return the size of everything in the index."""
    return sum(item['size'] for item in index.values())
