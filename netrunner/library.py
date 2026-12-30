"""Know what you have already saved, so nothing is fetched or lost twice. See challenges/10."""


def video_id(url):
    """Return the id from a youtu.be or youtube.com/watch address, or None."""
    raise NotImplementedError


def add(index, ident, title, size):
    """Record an item in index, a dict of {id: {'title': ..., 'size': ...}}.

    Return True if it was new. An item already there is left as it was.
    """
    raise NotImplementedError


def total_size(index):
    """Return the size of everything in the index."""
    raise NotImplementedError
