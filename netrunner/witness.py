"""A second person holds a note about a receipt. See challenges/07."""
import hashlib
import json


def _fingerprint(receipt):
    return hashlib.sha256(json.dumps(receipt, sort_keys=True).encode('utf-8')).hexdigest()


def witness(receipt, name):
    """Return {'witness': name, 'receipt_sha256': ...}."""
    return {'witness': name, 'receipt_sha256': _fingerprint(receipt)}


def agrees(receipt, note):
    """Return True only if the receipt is exactly what the witness saw."""
    return _fingerprint(receipt) == note['receipt_sha256']
