"""Turn a web page into a PDF with a Chromium browser you already have."""
import os
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

NAMES = ('chromium', 'chromium-browser', 'google-chrome', 'brave-browser', 'microsoft-edge')
MAC_APPS = (
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
)


def find_browser():
    """Return the path to a browser, or raise OSError. NETRUNNER_BROWSER overrides the search."""
    chosen = os.environ.get('NETRUNNER_BROWSER')
    if chosen:
        return chosen
    for name in NAMES:
        if shutil.which(name):
            return shutil.which(name)
    for path in MAC_APPS:
        if os.path.exists(path):
            return path
    raise OSError('No Chrome, Chromium, Brave or Edge found. Set NETRUNNER_BROWSER to its path.')


def render_pdf(url, path, timeout=60):
    """Print the page at url to a PDF file at path. Raise OSError if that fails."""
    if urlsplit(url).scheme not in ('http', 'https'):
        raise ValueError(f'Only http and https pages can be printed: {url}')
    path = os.path.abspath(path)
    # A throwaway profile keeps your own cookies and logins away from the page.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        command = [find_browser(), '--headless', '--disable-gpu', '--no-first-run',
                   '--use-mock-keychain',
                   '--no-pdf-header-footer', f'--user-data-dir={profile}', f'--print-to-pdf={path}']
        if os.environ.get('NETRUNNER_NO_SANDBOX') == '1':
            command.append('--no-sandbox')
        try:
            subprocess.run(command + [url], check=True, timeout=timeout,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except subprocess.SubprocessError as e:
            raise OSError(f'The browser could not print {url}: {e}') from e
    if not os.path.isfile(path) or os.path.getsize(path) == 0:
        raise OSError(f'The browser made no PDF for {url}')
