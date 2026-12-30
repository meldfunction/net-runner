# Who Links to Whom

**Practice:** Read
**Who it is for:** anyone curious about where a story came from
**Time:** one function at a time
**You need:** Python 3.10 or later and a text editor

## The moment
Five sites are all saying the same thing, and you cannot tell which one said it first or who is quoting whom.

## By hand
Save three articles on one subject, list the other sites each one links to, and draw the lines on paper.

## With a tool
Fill in `netrunner/linkmap.py`, which grows out of the old `url_extractor.py`. Each line on the map records how many links it stands for and which pages they came from, an idea borrowed from [complexitymaps](https://github.com/meldfunction/complexitymaps).

```
python3 -m unittest discover -s challenges/tests -p test_linkmap.py
```

## Compare
Find one line on your map and ask what it really shows, since a link can mean agreement, attack or an advertisement.

## Care
A map of public articles is fine, but think hard before you map what private people link to.
