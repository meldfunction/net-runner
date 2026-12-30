# Receipt

**Practice:** Keep
**Who it is for:** anyone who has read a file in Python
**Time:** one function at a time
**You need:** Python 3.10 or later and a text editor

## The moment
You saved a page to prove what it said, and now someone asks how they know you did not edit it.

## By hand
Write down the address, the time and the file name of one page you saved, and ask what a stranger could check.

## With a tool
Fill in the two functions in `netrunner/receipt.py`, using `hashlib` from the standard library.

```
python3 -m unittest discover -s challenges/tests -p test_receipt.py
```

## Compare
Change one character in a saved file and run your check again.

## Care
A receipt shows that a file still matches its record. It does not prove what the website showed, or that the record itself was never rewritten. Work out who would need to hold a copy to make it harder to fake.
