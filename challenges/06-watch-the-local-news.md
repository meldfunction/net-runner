# Watch the Local News

**Practice:** Keep
**Who it is for:** anyone who cares what their town is being told
**Time:** one function at a time
**You need:** Python 3.10 or later and a text editor

## The moment
A notice about your street was online last week, and now the page says something else.

## By hand
Copy the headlines from one local site today, then compare them again tomorrow.

## With a tool
Fill in `netrunner/watch.py`. It grows out of the sketch in [the roadmap notes](../about/Future%20Roadmap%20DREDGE_RUNNER.md), which builds file names straight from feed titles, so a hostile title could write outside its folder. Do not run that sketch on a feed you do not control.

```
python3 -m unittest discover -s challenges/tests -p test_watch.py
```

## Compare
Look at what a feed leaves out, and ask how you would notice an edit to the article itself.

## Care
Fetch feeds politely, a few times a day at most, and treat everything inside them as untrusted.
