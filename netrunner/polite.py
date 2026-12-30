"""Rules a crawler follows so it behaves like a good guest. See challenges/03."""


def same_site(start_url, link):
    """Return True if link is an http or https page on the same host as start_url."""
    raise NotImplementedError


def allowed(robots_txt, url, agent='net-runner'):
    """Return True if the text of a robots.txt file lets this agent fetch url."""
    raise NotImplementedError


def crawl(start_url, get_links, max_pages=20, pause=lambda: None):
    """Visit pages breadth first, staying on one site.

    get_links(url) returns the links found on that page. Call pause() between
    requests, never visit a page twice, and stop after max_pages.
    Return the visited addresses in order.
    """
    raise NotImplementedError
