# Fix the Scraper

**Practice:** Keep
**Who it is for:** anyone learning Python who has read a little code and wants a real problem
**Time:** one level at a time
**You need:** Python 3.10 or later, git and a text editor

## The moment
The tool runs, shows you a friendly menu, and then does the wrong thing. Most real programming starts here.

## Set up
Fork this repository, clone your fork, and install the libraries.

```
pip install -r requirements.txt
python3 cli.py
```

Turning web pages into PDFs also needs [wkhtmltopdf](https://wkhtmltopdf.org), which is no longer maintained, so use it only on pages you trust.

## Level 1: the crash
Choose menu item 2, give it a folder, then name one HTML file in that folder.

- **You will see** a `NameError`.
- **Find out** where the missing function lives and how Python learns about it.
- **Done when** the menu prints the links it found.

## Level 2: the count that is always zero
Crawl a small site with depth 1 and read the last message.

- **You will see** files saved, followed by a count of zero.
- **Find out** what `process_url` adds to the set it returns. Printing the set at each step helps.
- **Done when** the count matches the number of pages saved.

## Level 3: the pages that all fail
Put a few ordinary web addresses in a text file, then choose menu item 1 and then option 3.

- **You will see** every ordinary page counted as a failure.
- **Find out** what `download_pdf` does when a reply is not already a PDF.
- **Done when** web pages and PDF links are both saved, using one shared function.

## Level 4: the file you should not trust
Read `progress_tracker.py` and look up the warning at the top of Python's `pickle` documentation.

- **Find out** what could happen if someone else wrote that file, and what the program uses the saved progress for.
- **Done when** you have removed it or replaced it, and can say why.

## With a tool
Ask a search engine or an AI model for a hint after you have tried for a while. Ask it to explain the error, and write the change yourself.

## Compare
For each level, write down what you guessed first and what the cause turned out to be. Once you have tried, you can read one answer on the [solutions branch](https://github.com/meldfunction/net-runner/tree/solutions).

## Care
Test against your own pages or a practice site, and pause between requests.

## Keep going
Write a test for each level so the bug cannot come back. Then pick your own problem and add it as a new challenge.
