# Be a Good Guest

**Practice:** Keep
**Who it is for:** anyone who has finished a first Python function
**Time:** one function at a time
**You need:** Python 3.10 or later and a text editor

## The moment
Your crawler works, and a few minutes later it has wandered across the whole web and is hammering somebody's small server.

## By hand
Open a site's `robots.txt` in your browser, then list the pages you would visit and the ones it asks you to leave alone.

## With a tool
Fill in the three functions in `netrunner/polite.py`, and run the tests until they pass.

```
python3 -m unittest discover -s challenges/tests -p test_polite.py
```

The standard library has what you need, so look at `urllib.parse`, `urllib.robotparser` and `collections.deque`.

## Compare
Which rule would you have forgotten if no test had asked for it?

## Care
These tests use an invented site and make no requests. Before you crawl a real one, read its terms.
