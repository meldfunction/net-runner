"""A different alias for every service, so you can tell who leaked it. See challenges/09."""

ADJECTIVES = ['amber', 'cedar', 'copper', 'dusk', 'flint', 'indigo', 'maple', 'quartz']
NOUNS = ['anvil', 'beacon', 'brook', 'cairn', 'glade', 'harbor', 'lantern', 'ridge']


def alias_for(service, book, domain, choose):
    """Return the alias for a service, making one the first time."""
    if service not in book:
        taken = set(book.values())
        if len(taken) >= len(ADJECTIVES) * len(NOUNS):
            raise ValueError('Every word pair is used. Add more words.')
        alias = None
        while alias is None or alias in taken:
            alias = f'{choose(ADJECTIVES)}-{choose(NOUNS)}@{domain}'
        book[service] = alias
    return book[service]


def who_leaked(address, book):
    """Return the service an alias was given to, or None."""
    return next((s for s, a in book.items() if a.lower() == address.lower()), None)
