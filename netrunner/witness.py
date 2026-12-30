"""A second person holds a note about a receipt. See challenges/07."""


def witness(receipt, name):
    """Return {'witness': name, 'receipt_sha256': ...}.

    The hash covers the whole receipt written as JSON with sorted keys.
    """
    raise NotImplementedError


def agrees(receipt, note):
    """Return True only if the receipt is exactly what the witness saw."""
    raise NotImplementedError
