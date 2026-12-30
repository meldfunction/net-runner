# Second Witness

**Practice:** Guard
**Who it is for:** anyone who has finished [Receipt](04-receipt.md)
**Time:** one function at a time
**You need:** Python 3.10 or later and a text editor, plus a friend

## The moment
You made the receipt and you keep the receipt, so a doubter can say you rewrote both.

## By hand
Read your receipt aloud to a friend and have them write down the last eight characters of its hash.

## With a tool
Fill in `netrunner/witness.py` so that your friend can hold a small note that exposes any later edit.

```
python3 -m unittest discover -s challenges/tests -p test_witness.py
```

## Compare
What can your friend prove now that you could not prove alone?

## Care
This note is not a signature and does not prove who wrote it. It only helps while the witness keeps their own copy.
