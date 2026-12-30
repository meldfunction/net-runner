"""A record of what was saved, from where and when. See challenges/04."""


def make_receipt(url, path, when):
    """Return a dict with the keys url, file, saved_at and sha256.

    file is the name of the file without its folder, saved_at is when.isoformat(),
    and sha256 is the hash of the file's contents as hexadecimal text.
    """
    raise NotImplementedError


def check_receipt(receipt, folder):
    """Return True only if the file is still in folder and has not changed."""
    raise NotImplementedError
