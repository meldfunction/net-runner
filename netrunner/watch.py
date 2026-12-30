"""Notice what is new, changed or gone in a news feed. See challenges/06."""


def read_feed(xml_text):
    """Return {link: title} for the items of an RSS 2.0 feed."""
    raise NotImplementedError


def safe_name(title):
    """Turn a title into a file name that cannot leave its folder.

    Keep letters, digits, - and _, use _ for everything else, allow at most
    80 characters, and return 'untitled' if nothing is left.
    """
    raise NotImplementedError


def changes(before, after):
    """Compare two results of read_feed.

    Return {'new': [...], 'changed': [...], 'gone': [...]} as sorted lists of links.
    """
    raise NotImplementedError
