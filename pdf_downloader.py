import hashlib
import logging
import os
import random
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

import pdfkit
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

from url_extractor import is_valid_url

# Local file access stays off so a web page cannot pull files from this machine into its PDF.
PDFKIT_OPTIONS = {'load-error-handling': 'ignore', 'disable-local-file-access': None}


class PDFDownloader:
    """Saves a URL as a PDF: existing PDFs are downloaded, web pages are converted."""

    def __init__(self, concurrency_level=5, log_file='pdf_downloader.log', user_agent=None):
        self.concurrency_level = concurrency_level
        self.logger = self._setup_logger(log_file)
        self.user_agent = user_agent or 'Netrunner PDF Downloader/1.0'
        self.successful_downloads = 0
        self.failed_downloads = 0

    def _setup_logger(self, log_file):
        logger = logging.getLogger('pdf_downloader')
        logger.setLevel(logging.DEBUG)
        if not logger.handlers:
            fh = logging.FileHandler(log_file)
            fh.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
            logger.addHandler(fh)
        return logger

    def save(self, url, output_dir, max_retries=3):
        """Returns the path of the saved PDF, or None if the URL could not be saved."""
        if not is_valid_url(url):
            self.logger.warning(f"Skipping URL that is not http or https: {url}")
            return None

        for attempt in range(max_retries):
            try:
                response = requests.get(url, stream=True, timeout=30,
                                        headers={'User-Agent': self.user_agent})
                response.raise_for_status()

                if 'application/pdf' in response.headers.get('Content-Type', '').lower():
                    name = os.path.basename(urlparse(url).path)
                    filepath = self._filepath(url, output_dir, re.sub(r'\.pdf$', '', name, flags=re.I))
                    with open(filepath, 'wb') as f:
                        for chunk in response.iter_content(chunk_size=8192):
                            f.write(chunk)
                    if os.path.getsize(filepath) == 0:
                        os.remove(filepath)
                        self.logger.warning(f"Downloaded file was empty: {url}")
                        return None
                else:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    title = soup.title.string if soup.title and soup.title.string else ''
                    filepath = self._filepath(url, output_dir, title)
                    pdfkit.from_url(url, filepath, options=PDFKIT_OPTIONS)

                self.logger.info(f"Saved {url} to {filepath}")
                return filepath

            except requests.RequestException as e:
                self.logger.error(f"Error downloading {url} (attempt {attempt + 1}/{max_retries}): {e}")
                if attempt + 1 < max_retries:
                    time.sleep(random.uniform(1, 3))
            except OSError as e:
                # pdfkit raises OSError when wkhtmltopdf is missing or fails
                self.logger.error(f"Error saving {url}: {e}")
                return None

        return None

    def _filepath(self, url, output_dir, name):
        # The hash keeps two pages with the same title from overwriting each other.
        name = re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_')[:80] or 'page'
        digest = hashlib.sha256(url.encode('utf-8')).hexdigest()[:8]
        return os.path.join(output_dir, f"{name}_{digest}.pdf")

    def download_pdfs(self, urls, output_dir):
        os.makedirs(output_dir, exist_ok=True)

        with ThreadPoolExecutor(max_workers=self.concurrency_level) as executor:
            future_to_url = {executor.submit(self.save, url, output_dir): url for url in urls}

            with tqdm(total=len(future_to_url), unit="file", desc="Saving PDFs") as progress_bar:
                for future in as_completed(future_to_url):
                    try:
                        saved = future.result()
                    except Exception as e:
                        self.logger.error(f"Unexpected error for {future_to_url[future]}: {e}")
                        saved = None
                    if saved:
                        self.successful_downloads += 1
                    else:
                        self.failed_downloads += 1
                    progress_bar.update(1)
