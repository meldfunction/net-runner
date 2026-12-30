"""Who links to whom, worked out from saved web pages. See challenges/05."""


def links_in(html):
    """Return (home, links) for one saved page.

    home is the page's own address, taken from <link rel="canonical"> or <base href>,
    or None. links is a list of every http or https address the page links to,
    with relative addresses resolved against home.
    """
    raise NotImplementedError


def link_map(pages):
    """Take a dict of {file name: html} and return (edges, skipped).

    Each edge is {'a': site, 'b': site, 'n': count, 'why': the sorted file names}.
    Links within one site are left out. Edges are ordered by n, largest first, then by a and b.
    skipped lists the files whose own address could not be worked out.
    """
    raise NotImplementedError
