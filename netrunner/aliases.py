"""A different alias for every service, so you can tell who leaked it. See challenges/09."""


def alias_for(service, book, domain, choose):
    """Return the alias for a service, making one the first time.

    book is a dict of {service: alias} that you keep private. choose(words) picks
    one word from a list, so pass secrets.choice. An alias looks like
    'amber-anvil@your.domain' and no two services may share one.
    """
    raise NotImplementedError


def who_leaked(address, book):
    """Return the service an alias was given to, or None."""
    raise NotImplementedError
