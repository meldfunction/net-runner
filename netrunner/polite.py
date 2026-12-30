"""Rules a crawler follows so it behaves like a good guest. See challenges/03."""
from collections import deque
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser


def same_site(start_url, link):
    """Return True if link is an http or https page on the same host as start_url."""
    parsed = urlparse(link)
    return parsed.scheme in ('http', 'https') and parsed.netloc == urlparse(start_url).netloc


def allowed(robots_txt, url, agent='net-runner'):
    """Return True if the text of a robots.txt file lets this agent fetch url."""
    parser = RobotFileParser()
    parser.parse(robots_txt.splitlines())
    return parser.can_fetch(agent, url)


def crawl(start_url, get_links, max_pages=20, pause=lambda: None):
    """Visit pages breadth first, staying on one site, and return them in order."""
    queue, seen, visited = deque([start_url]), {start_url}, []
    while queue and len(visited) < max_pages:
        if visited:
            pause()
        url = queue.popleft()
        visited.append(url)
        for link in get_links(url):
            if link not in seen and same_site(start_url, link):
                seen.add(link)
                queue.append(link)
    return visited
