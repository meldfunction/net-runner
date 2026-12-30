# A Name for Every Door

**Practice:** Guard
**Who it is for:** anyone whose inbox is full of mail they never asked for
**Time:** one function at a time
**You need:** Python 3.10 or later and a text editor

## The moment
Spam arrives at the address you have given to two hundred places, and you cannot tell which one sold it.

## By hand
List five services you signed up for, and check how many of them have the same address.

## With a tool
Fill in `netrunner/aliases.py`. The idea comes from [tinted-windows](https://github.com/meldfunction/tinted-windows), where each service gets its own pair of random words.

```
python3 -m unittest discover -s challenges/tests -p test_aliases.py
```

To receive mail at your aliases you need an alias service or a domain of your own.

## Compare
The original script builds part of each example address with Python's `hash()`. Run it twice with the same word pair and find out why that part changes.

## Care
Keep your alias book private, and use aliases to protect yourself and never to pretend to be somebody else.
