"""A record of what was saved, from where and when. See challenges/04."""
import hashlib
import os


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def make_receipt(url, path, when):
    """Return a dict with the keys url, file, saved_at and sha256."""
    return {'url': url, 'file': os.path.basename(path),
            'saved_at': when.isoformat(), 'sha256': _sha256(path)}


def check_receipt(receipt, folder):
    """Return True only if the file is still in folder and has not changed."""
    path = os.path.join(folder, os.path.basename(receipt['file']))
    return os.path.isfile(path) and _sha256(path) == receipt['sha256']
